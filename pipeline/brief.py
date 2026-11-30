import json
import re
import time

from . import CONTENT, ROOT

DAYS = 4


def section(text, num):
    m = re.search(rf"^## {num}\..*?(?=^## \d+\.|\Z)", text, re.S | re.M)
    return m.group(0) if m else ""


def latest_status(sec, max_lines=18):
    lines = sec.splitlines()[1:]
    out, started = [], False
    for l in lines:
        if l.startswith("- **"):
            if started:
                break
            started = True
        if started:
            out.append(l[:220])
    return out[:max_lines]


def immediate(sec, max_lines=6):
    out = []
    for l in sec.splitlines()[1:]:
        if re.match(r"^\d+\.|^0\.", l):
            break
        if l.strip():
            out.append(l[:400])
    return out[:max_lines]


def inflight(next_action):
    now = time.time()
    rows = []
    for p in sorted(CONTENT.glob("C*/manifest.json")):
        if now - p.stat().st_mtime > DAYS * 86400:
            continue
        try:
            m = json.loads(p.read_text())
        except ValueError:
            continue
        nxt = next_action(m)
        if str(nxt).startswith("research") and any(k.startswith("gate:publish") for k in m.get("stages", {})):
            continue
        rows.append(f"{m['id']} Ep{m.get('episode') or '-'} [{','.join(m.get('languages', []))}] {m.get('style', '')}: next {nxt}")
    return rows


def run(next_action):
    text = (ROOT / "PROJECT_CONTEXT.md").read_text()
    out = ["# Session brief (instead of reading PROJECT_CONTEXT.md in full)", "", "## Next steps (§23, top)"]
    out += immediate(section(text, 23)) or ["(none written)"]
    out += ["", "## Latest status (§22, newest block)"]
    out += latest_status(section(text, 22)) or ["(none written)"]
    out += ["", f"## Episodes touched in the last {DAYS} days"]
    out += inflight(next_action) or ["(none)"]
    out += ["", "Read a specific PROJECT_CONTEXT section only when the task needs it: grep -n '^## ' PROJECT_CONTEXT.md, then sed -n 'a,bp'.",
            "Publishing health: python -m pipeline doctor · upload issues: docs/RUNBOOK.md"]
    return "\n".join(out)
