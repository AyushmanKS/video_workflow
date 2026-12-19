import html
import subprocess
import sys
import time

from . import DATA, ROOT

GRACE_S = 180


def busy(cid):
    try:
        out = subprocess.run(["ps", "-ax", "-o", "command"], capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.SubprocessError):
        return True
    keys = (f"pipeline aikeys {cid}", f"pipeline aivideo {cid}", f"pipeline produce {cid}", f"pipeline rig-qa {cid}", f"pipeline qa {cid}", f"studio.py {cid}", f"/content/{cid}/")
    return any(k in l for l in out.splitlines() for k in keys if "pipeline watch" not in l)


def send(title, text):
    from . import notify

    notify.enqueue_local(title, html.escape(text))


def run(cid, every=240, max_hours=8):
    from . import progress

    start = time.time()
    last_sent, last_line, idle_since = 0.0, None, None
    send(f"{cid} progress", f"Watching {cid}; updates every {every // 60} min.")
    while time.time() - start < max_hours * 3600:
        snap = progress.snapshot(cid)
        line = progress.oneline(snap)
        done = bool(snap["steps"]) and all(r["status"] == "done" for r in snap["steps"])
        if done:
            send(f"{cid} finished", line)
            return line
        if busy(cid):
            idle_since = None
        else:
            idle_since = idle_since or time.time()
            if time.time() - idle_since > GRACE_S:
                send(f"{cid} stopped", f"No {cid} job is running any more.\n{line}")
                return line
        if time.time() - last_sent >= every and line != last_line:
            send(f"{cid} progress", line)
            last_sent, last_line = time.time(), line
        time.sleep(30)
    send(f"{cid} watch ended", f"Stopped watching after {max_hours} h.\n{progress.oneline(progress.snapshot(cid))}")


def detach(cid, every):
    log = DATA / "logs" / f"watch-{cid}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    fh = open(log, "a")
    p = subprocess.Popen([sys.executable, "-m", "pipeline", "watch", cid, "--every", str(every), "--foreground"], cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT,
                         start_new_session=True)
    return p.pid, log
