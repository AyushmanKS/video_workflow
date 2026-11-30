import json
import subprocess
import sys
from datetime import datetime, timedelta

from . import CONTENT, DATA, PROFILES, ROOT, db, gates

LATE_OK = timedelta(hours=24)
WINDOW = timedelta(days=4)
NETWORK = ("BrokenPipe", "ConnectionReset", "ConnectionAborted", "ReadTimeout", "ConnectTimeout", "RemoteDisconnected", "IncompleteRead", "SSLError",
           "SSLEOFError", "TimeoutError", "timed out", "Temporary failure in name resolution", "Network error", "Max retries exceeded", "upload stalled")
STATE = DATA / "doctor_state.json"
LOG = DATA / "logs" / "doctor.log"
PLATFORMS = ("youtube", "instagram")


def now():
    return datetime.now(gates.IST)


def dropped():
    p = PROFILES / "languages_active.json"
    return json.loads(p.read_text()).get("dropped", []) if p.exists() else []


def is_dropped(m, lang):
    ep = m.get("episode")
    return any(d["lang"] == lang and ep is not None and ep >= d["from_episode"] for d in dropped()) and m.get("format") != "long"


def published():
    with db.connect() as con:
        return {(r[0], r[1]): r[2] for r in con.execute("SELECT variant_id, platform, url FROM publications")}


def queue_rows():
    with db.connect() as con:
        return {(r["content_id"], r["lang"]): dict(r) for r in con.execute("SELECT * FROM publish_queue WHERE platform='youtube'")}


def ig_jobs():
    from . import igschedule

    return {j["variant"]: j for j in igschedule.jobs()}


def manifests():
    for p in sorted(CONTENT.glob("C*/manifest.json")):
        try:
            yield json.loads(p.read_text())
        except ValueError:
            continue


def network_error(text):
    return any(k in (text or "") for k in NETWORK)


def item(m, lang, platform, at, state, action=None, detail="", owner=False):
    return {"cid": m["id"], "episode": m.get("episode"), "lang": lang, "platform": platform, "approved": at.isoformat() if at else None,
            "state": state, "action": action, "detail": detail, "owner": owner}


def diagnose(t=None):
    t = t or now()
    live = published()
    queue = queue_rows()
    jobs = ig_jobs()
    out = []
    for m in manifests():
        for platform in PLATFORMS:
            for lang, e in gates.entries(m, gates.publish_key(platform)).items():
                if e.get("status") != "approved" or not e.get("time") or e.get("time") == gates.NOW:
                    continue
                at = gates.parse_time(e["time"]).astimezone(gates.IST)
                variant = f"{m['id']}-{lang}"
                job = jobs.get(variant)
                if (variant, platform) in live:
                    if platform == "instagram" and job:
                        out.append(item(m, lang, platform, at, "live", "remove_job", "posted; a leftover scheduler job is still installed"))
                    elif t - at < WINDOW:
                        out.append(item(m, lang, platform, at, "live"))
                    continue
                if t - at > WINDOW + LATE_OK:
                    continue
                if is_dropped(m, lang):
                    out.append(item(m, lang, platform, at, "dropped", "remove_job" if job else None, "language dropped (profiles/languages_active.json); not posting"))
                    continue
                late = t - at
                if platform == "instagram":
                    want = at.strftime("%m-%d %H:%M")
                    if late <= timedelta(0):
                        if job and job["when"] == want:
                            out.append(item(m, lang, platform, at, "scheduled"))
                        else:
                            out.append(item(m, lang, platform, at, "no_job", "install_job",
                                            f"no scheduler job at the approved time {want}" + (f" (job is at {job['when']})" if job else "")))
                    elif late <= LATE_OK:
                        if late < GRACE or running(variant) or recent_log(variant):
                            out.append(item(m, lang, platform, at, "posting", None, "post in progress or just due"))
                        else:
                            out.append(item(m, lang, platform, at, "late", "post_now", f"approved time passed {hours(late)} ago and it is not live; still inside the 24 h window"))
                    else:
                        out.append(item(m, lang, platform, at, "missed", "remove_job" if job else None,
                                        f"approved time passed {hours(late)} ago (over 24 h); needs a new time", owner=True))
                    continue
                q = queue.get((m["id"], lang))
                status, err = (q or {}).get("status"), (q or {}).get("last_error") or ""
                if late > -gates_min_lead():
                    out.append(item(m, lang, platform, at, "missed", None,
                                    f"approved time {'passed ' + hours(late) + ' ago' if late > timedelta(0) else 'is too close'} and it is not on YouTube; needs a new time" + (f" (last error: {err[:120]})" if err else ""),
                                    owner=True))
                elif status == "failed" and err.startswith("possible duplicate"):
                    out.append(item(m, lang, platform, at, "duplicate?", "verify_duplicate", err[:160]))
                elif status in ("failed", "backoff") and network_error(err) and status == "failed":
                    out.append(item(m, lang, platform, at, "failed", "requeue", f"network error: {err[:120]}"))
                elif status == "failed":
                    out.append(item(m, lang, platform, at, "failed", None, err[:200], owner=True))
                elif not q:
                    out.append(item(m, lang, platform, at, "not_queued", "enqueue", "approved but not in the upload queue"))
                else:
                    risk = " — under 6 h to go and not uploaded yet" if at - t < timedelta(hours=6) else ""
                    out.append(item(m, lang, platform, at, "queued", None, f"{status}{(': ' + err[:100]) if err and status != 'queued' else ''}{risk}"))
    return out


def gates_min_lead():
    from . import queue

    return queue.MIN_LEAD


GRACE = timedelta(minutes=45)
QUIET = timedelta(minutes=20)


def recent_log(variant):
    p = DATA / "logs" / f"ig-{variant}.log"
    return p.exists() and now() - datetime.fromtimestamp(p.stat().st_mtime, gates.IST) < QUIET


def hours(d):
    h = d.total_seconds() / 3600
    return f"{h:.0f} h" if h >= 1 else f"{d.total_seconds() / 60:.0f} min"


def running(variant):
    cid, _, lang = variant.partition("-")
    try:
        out = subprocess.run(["ps", "-ax", "-o", "command"], capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError):
        return False
    return any(f"publish {cid} --lang {lang} --platform instagram" in l for l in out.splitlines())


def post_now(it):
    variant = f"{it['cid']}-{it['lang']}"
    if running(variant) or recent_log(variant):
        return "a post for this Reel is running or just ran; not starting another"
    log = DATA / "logs" / f"ig-{variant}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["/usr/bin/caffeinate", "-i", "-m", sys.executable, "-m", "pipeline", "publish", it["cid"], "--lang", it["lang"], "--platform", "instagram", "--now", "--yes", "--at", it["approved"]]
    fh = open(log, "a")
    fh.write(f"\n--- doctor: late post started {now().isoformat(timespec='seconds')} ---\n")
    fh.flush()
    subprocess.Popen(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT, start_new_session=True)
    return f"started the late Instagram post (log {log.relative_to(ROOT)})"


def youtube_title(cid, lang):
    return json.loads((CONTENT / cid / lang / "publish.json").read_text())["youtube"]["title"]


def verify_duplicate(it):
    import re

    q = queue_rows().get((it["cid"], it["lang"])) or {}
    vid = re.search(r"\(([\w-]{11})\)", q.get("last_error") or "")
    if not vid:
        return "no video id in the queue error; check YouTube Studio", True
    script = ("import json,sys; sys.path.insert(0, %r); import publish; s=publish.youtube_service(); "
              "r=s.videos().list(part='snippet,status', id=%r).execute().get('items', []); "
              "print(json.dumps([{'title': v['snippet']['title'], 'privacy': v['status'].get('privacyStatus'), 'publishAt': v['status'].get('publishAt'), 'publishedAt': v['snippet'].get('publishedAt')} for v in r]))") % (str(ROOT), vid.group(1))
    try:
        r = subprocess.run([sys.executable, "-c", script], cwd=ROOT, capture_output=True, text=True, timeout=120)
        found = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 and r.stdout.strip() else None
    except (subprocess.SubprocessError, ValueError, IndexError):
        found = None
    if found is None:
        return "YouTube check failed (network or sign-in); will try again on the next run", False
    if not found:
        set_queue(it, "queued", None)
        return f"video {vid.group(1)} no longer exists on YouTube; re-queued the upload", False
    v = found[0]
    if v["title"] != youtube_title(it["cid"], it["lang"]):
        return f"video {vid.group(1)} has a different title ({v['title'][:60]}); check YouTube Studio", True
    record_youtube(it, vid.group(1), v)
    set_queue(it, "done", None)
    return f"the 'duplicate' {vid.group(1)} is this episode's upload ({v['privacy']}, publishAt {v.get('publishAt') or '-'}); recorded it and closed the queue item", False


def record_youtube(it, video_id, v):
    variant = f"{it['cid']}-{it['lang']}"
    url = f"https://youtube.com/shorts/{video_id}"
    meta = json.loads((CONTENT / it["cid"] / it["lang"] / "publish.json").read_text())
    log = CONTENT / it["cid"] / it["lang"] / "published.json"
    entries = json.loads(log.read_text()) if log.exists() else []
    if not any(e.get("id") == video_id for e in entries):
        entries.append({"video": str(CONTENT / it["cid"] / it["lang"] / f"{variant}.mp4"), "platform": "youtube", "id": video_id, "url": url,
                        "privacy": v.get("privacy"), "scheduled_for": v.get("publishAt"), "recorded_by": "doctor (stalled upload confirmed on YouTube)"})
        log.write_text(json.dumps(entries, indent=2, ensure_ascii=False))
    with db.connect() as con:
        con.execute("INSERT OR REPLACE INTO publications (variant_id, platform, platform_id, url, privacy, scheduled_for, published_at, slot, metadata, created_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (variant, "youtube", video_id, url, v.get("privacy"), v.get("publishAt"), None if v.get("publishAt") else db.now(),
                     gates.parse_time(it["approved"]).astimezone(gates.IST).strftime("%H:%M"), json.dumps(meta, ensure_ascii=False), db.now()))


def set_queue(it, status, err):
    with db.connect() as con:
        con.execute("UPDATE publish_queue SET status=?, last_error=?, next_try_at=NULL, updated_at=? WHERE content_id=? AND lang=? AND platform='youtube'",
                    (status, err, db.now(), it["cid"], it["lang"]))


def apply(it):
    from . import igschedule, queue

    a = it["action"]
    variant = f"{it['cid']}-{it['lang']}"
    if a == "install_job":
        igschedule.install(it["cid"], it["lang"], gates.parse_time(it["approved"]))
        return f"installed the Instagram job for {gates.parse_time(it['approved']).astimezone(gates.IST).strftime('%d %b %H:%M')}", False
    if a == "remove_job":
        igschedule.remove(variant)
        return "removed the leftover Instagram job", False
    if a == "post_now":
        return post_now(it), False
    if a == "requeue":
        set_queue(it, "queued", None)
        return "re-queued the upload; the queue checks YouTube for a partial upload first", False
    if a == "enqueue":
        with db.connect() as con:
            queue.add(con, it["cid"], [it["lang"]])
        return "added to the upload queue", False
    if a == "verify_duplicate":
        return verify_duplicate(it)
    return "no automatic fix", True


def render(items, fixes=None):
    fixes = fixes or {}
    order = {"missed": 0, "failed": 1, "duplicate?": 2, "late": 3, "no_job": 4, "not_queued": 5, "posting": 6, "queued": 7, "scheduled": 8, "dropped": 9, "live": 10}
    rows = sorted(items, key=lambda i: (order.get(i["state"], 5), i["approved"] or "", i["platform"], i["cid"], i["lang"]))
    bad = [i for i in rows if i["state"] not in ("live", "scheduled", "queued", "posting", "dropped")]
    owner = [i for i in rows if i["owner"] and not fixes.get(key(i), (None, False))[0]]
    lines = [f"Publishing health · {now().strftime('%d %b %H:%M IST')}", f"{len(rows)} approved posts in the last {WINDOW.days} days and upcoming · {len(bad)} need attention · {len(owner)} need you", ""]
    for i in rows:
        mark = {"live": "✅", "scheduled": "🕒", "queued": "🕒", "posting": "⏳", "dropped": "➖"}.get(i["state"], "⚠️")
        at = gates.parse_time(i["approved"]).astimezone(gates.IST).strftime("%d %b %H:%M") if i["approved"] else "-"
        line = f"{mark} Ep {i['episode']} {i['lang']} {i['platform'][:2].upper()} {at} — {i['state']}"
        if i["detail"]:
            line += f": {i['detail']}"
        if key(i) in fixes:
            line += f"\n    → {fixes[key(i)][0]}"
        lines.append(line)
    if owner:
        lines += ["", "Needs you (reply in chat, or run in Terminal):"]
        for i in owner:
            lines.append(f"• Ep {i['episode']} {i['lang']} {i['platform']}: approve a new time, e.g. "
                         f"python -m pipeline approve {i['cid']} publish --platform {i['platform']} --langs {i['lang']} --at <YYYY-MM-DDTHH:MM+05:30>, then python -m pipeline doctor --fix")
    return "\n".join(lines)


def key(i):
    return (i["cid"], i["lang"], i["platform"])


def run(fix=False, notify=False, quiet=False):
    items = diagnose()
    fixes = {}
    if fix:
        for i in items:
            if i["action"]:
                try:
                    fixes[key(i)] = apply(i)
                except Exception as ex:
                    fixes[key(i)] = (f"fix failed: {type(ex).__name__}: {str(ex)[:120]}", True)
    text = render(items, fixes)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a") as fh:
        fh.write(text + "\n\n")
    (DATA / "reports").mkdir(parents=True, exist_ok=True)
    (DATA / "reports" / "doctor-latest.txt").write_text(text)
    if notify:
        alert(items, fixes, text)
    if not quiet:
        print(text)
    return items, fixes, text


def alert(items, fixes, text):
    sig = sorted(f"{i['cid']}-{i['lang']}-{i['platform']}-{i['state']}" for i in items if i["state"] not in ("live", "scheduled", "queued", "posting", "dropped"))
    sig += sorted(f"fix:{k[0]}-{k[1]}-{k[2]}:{v[0][:40]}" for k, v in fixes.items())
    try:
        old = json.loads(STATE.read_text())
    except (OSError, ValueError):
        old = {}
    if not sig or sig == old.get("sig"):
        return False
    STATE.write_text(json.dumps({"sig": sig, "at": now().isoformat()}))
    try:
        from . import notify

        import html as h

        notify.enqueue_local("Publishing doctor", "<pre>" + h.escape(text[:3500]) + "</pre>")
    except Exception:
        return False
    return True


def due(minutes=10):
    try:
        last = datetime.fromisoformat(json.loads((DATA / "doctor_last_run.json").read_text())["at"])
    except (OSError, ValueError, KeyError):
        last = None
    if last and now() - last < timedelta(minutes=minutes):
        return False
    (DATA / "doctor_last_run.json").write_text(json.dumps({"at": now().isoformat()}))
    return True
