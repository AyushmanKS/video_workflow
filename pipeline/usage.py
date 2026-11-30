import json
import re
import time
from collections import Counter, defaultdict
from pathlib import Path

from . import ROOT

PROJECTS = Path.home() / ".claude" / "projects"
W = {"input_tokens": 1.0, "cache_creation_input_tokens": 1.25, "cache_read_input_tokens": 0.05, "output_tokens": 5.0}
BIG_CONTEXT = 200_000
BASH = [("monitor/poll", r"ps -ax|progress .*--oneline|tail -\d+ .*log|sleep \d|until \["), ("render/produce", r"pipeline produce|studio\.py"),
        ("rig qa", r"rig-qa|puppetstudio\.py|riggrid|rigpreview"), ("images/frames", r"ffmpeg|PIL|Image\.|swift "),
        ("publish/queue", r"publish|queue|ig-jobs|doctor"), ("analytics", r"analytics|insights|performance"), ("git", r"\bgit "),
        ("lint/qa/tests", r"pipeline (lint|qa)|pytest"), ("file reads", r"\b(cat|sed -n|head|grep|ls)\b")]


def project_dir():
    d = PROJECTS / ("-" + str(ROOT).strip("/").replace("/", "-"))
    return d if d.exists() else None


def weight(u):
    return sum(u.get(k, 0) * w for k, w in W.items())


def category(c):
    name, inp = c.get("name"), c.get("input") or {}
    if name == "Bash":
        cmd = inp.get("command") or ""
        return "Bash: " + next((k for k, rx in BASH if re.search(rx, cmd)), "other")
    if name == "Read":
        return "Read: image" if re.search(r"\.(png|jpe?g|pdf)$", inp.get("file_path", ""), re.I) else "Read: text"
    return name


def scan(path, label, since, sessions, cost, calls):
    msgs, order = {}, []
    for line in open(path, errors="ignore"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        m = o.get("message") or {}
        if o.get("type") != "assistant" or not isinstance(m, dict) or not m.get("usage"):
            continue
        ts = o.get("timestamp", "")
        if since and ts and ts < since:
            continue
        mid = m.get("id") or o.get("uuid")
        if mid not in msgs:
            msgs[mid] = {"u": m["usage"], "uses": []}
            order.append(mid)
        msgs[mid]["uses"] += [c for c in m.get("content") or [] if isinstance(c, dict) and c.get("type") == "tool_use"]
    for mid in order:
        x = msgs[mid]
        u, e = x["u"], weight(x["u"])
        ctx = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
        s = sessions[label]
        s["requests"] += 1
        s["weighted"] += e
        s["ctx_sum"] += ctx
        s["ctx_max"] = max(s["ctx_max"], ctx)
        s["big"] += ctx > BIG_CONTEXT
        uses = x["uses"] or [{"name": "(reply)"}]
        for c in uses:
            k = category(c)
            cost[k] += e / len(uses)
            calls[k] += 1


def report(days=7):
    d = project_dir()
    if not d:
        return "usage: no Claude Code transcripts found for this project"
    since = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - days * 86400)) if days else None
    sessions, cost, calls = defaultdict(Counter), Counter(), Counter()
    for f in d.glob("*.jsonl"):
        if days and f.stat().st_mtime < time.time() - days * 86400:
            continue
        scan(f, f"session {f.stem[:8]}", since, sessions, cost, calls)
        sub = d / f.stem / "subagents"
        if sub.exists():
            for s in sub.glob("*.jsonl"):
                kind = "agent"
                meta = s.with_suffix(".meta.json")
                if meta.exists():
                    try:
                        kind = json.loads(meta.read_text()).get("agentType") or kind
                    except ValueError:
                        pass
                scan(s, f"subagent {kind}", since, sessions, cost, calls)
    total = sum(v["weighted"] for v in sessions.values()) or 1
    req = sum(v["requests"] for v in sessions.values())
    out = [f"Claude Code usage, last {days} days · {total / 1e6:.1f}M weighted tokens over {req} requests",
           "(weights: cache read 0.05, cache write 1.25, input 1, output 5 — relative, not plan percentages)", "", "By session / subagent:"]
    for k, v in sorted(sessions.items(), key=lambda kv: -kv[1]["weighted"])[:10]:
        avg = v["ctx_sum"] / max(v["requests"], 1)
        flag = "  ⚠ long context" if avg > BIG_CONTEXT else ""
        out.append(f"  {k:30} {100 * v['weighted'] / total:5.1f}%  {v['requests']:5} req  avg context {avg / 1e3:4.0f}k  max {v['ctx_max'] / 1e3:4.0f}k{flag}")
    out += ["", "By action (each request's cost split over the tools it called):"]
    for k, v in cost.most_common(12):
        out.append(f"  {k:24} {100 * v / total:5.1f}%  calls {calls[k]:5}")
    big = sum(v["big"] for v in sessions.values())
    out += ["", f"Requests with over {BIG_CONTEXT // 1000}k context: {big} of {req} ({100 * big / max(req, 1):.0f}%). Target: near 0 — start a new session or /clear at each stage."]
    if calls.get("Read: image", 0) > 50:
        out.append(f"Images read directly: {calls['Read: image']}. Use `python -m pipeline contact`/`sheet` and the reviewer subagent instead.")
    return "\n".join(out)
