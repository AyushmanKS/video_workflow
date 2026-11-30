from datetime import datetime, timedelta

from pipeline import doctor, gates

T = datetime(2026, 12, 1, 12, 0, tzinfo=gates.IST)


def manifest(cid, ep, yt, ig):
    entry = lambda t: {"status": "approved", "time": t.isoformat()}
    return {"id": cid, "episode": ep, "format": "short",
            "stages": {"gate:publish:youtube": {"entries": {k: entry(v) for k, v in yt.items()}},
                       "gate:publish:instagram": {"entries": {k: entry(v) for k, v in ig.items()}}}}


def setup(monkeypatch, ms, live=(), queue=None, jobs=None):
    monkeypatch.setattr(doctor, "manifests", lambda: iter(ms))
    monkeypatch.setattr(doctor, "published", lambda: {k: "u" for k in live})
    monkeypatch.setattr(doctor, "queue_rows", lambda: queue or {})
    monkeypatch.setattr(doctor, "ig_jobs", lambda: jobs or {})
    monkeypatch.setattr(doctor, "running", lambda v: False)
    monkeypatch.setattr(doctor, "recent_log", lambda v: False)
    monkeypatch.setattr(doctor, "dropped", lambda: [{"lang": "gu", "from_episode": 16}])


def states(items):
    return {(i["cid"], i["lang"], i["platform"]): (i["state"], i["action"], i["owner"]) for i in items}


def test_instagram_states(monkeypatch):
    future = T + timedelta(hours=8)
    m = manifest("C0100", 20, {}, {"te": future, "mr": future, "hi": T - timedelta(hours=3), "en": T - timedelta(hours=30), "gu": future})
    jobs = {"C0100-mr": {"when": future.strftime("%m-%d %H:%M")}}
    setup(monkeypatch, [m], jobs=jobs)
    s = states(doctor.diagnose(T))
    assert s[("C0100", "te", "instagram")] == ("no_job", "install_job", False)
    assert s[("C0100", "mr", "instagram")][0] == "scheduled"
    assert s[("C0100", "hi", "instagram")] == ("late", "post_now", False)
    assert s[("C0100", "en", "instagram")][0] == "missed" and s[("C0100", "en", "instagram")][2]
    assert s[("C0100", "gu", "instagram")][0] == "dropped"


def test_instagram_grace_and_leftover_job(monkeypatch):
    m = manifest("C0101", 12, {}, {"hi": T - timedelta(minutes=10), "en": T - timedelta(hours=2)})
    setup(monkeypatch, [m], live=[("C0101-en", "instagram")], jobs={"C0101-en": {"when": "x"}})
    s = states(doctor.diagnose(T))
    assert s[("C0101", "hi", "instagram")][0] == "posting"
    assert s[("C0101", "en", "instagram")] == ("live", "remove_job", False)


def test_youtube_states(monkeypatch):
    future = T + timedelta(days=1)
    m = manifest("C0102", 12, {"te": future, "mr": future, "hi": future, "en": future, "gu": T - timedelta(hours=2)}, {})
    queue = {("C0102", "te"): {"status": "failed", "last_error": "BrokenPipeError: [Errno 32] Broken pipe"},
             ("C0102", "mr"): {"status": "failed", "last_error": "possible duplicate: a video with this title exists (tp56xvsLLqc); check YouTube Studio before retrying"},
             ("C0102", "hi"): {"status": "waiting", "last_error": "daily cap"}}
    setup(monkeypatch, [m], queue=queue)
    s = states(doctor.diagnose(T))
    assert s[("C0102", "te", "youtube")] == ("failed", "requeue", False)
    assert s[("C0102", "mr", "youtube")] == ("duplicate?", "verify_duplicate", False)
    assert s[("C0102", "hi", "youtube")][0] == "queued"
    assert s[("C0102", "en", "youtube")] == ("not_queued", "enqueue", False)
    assert s[("C0102", "gu", "youtube")][0] == "missed" and s[("C0102", "gu", "youtube")][2]


def test_network_error_classifier():
    assert doctor.network_error("requests.exceptions.ReadTimeout: HTTPSConnectionPool")
    assert doctor.network_error("BrokenPipeError: [Errno 32] Broken pipe")
    assert not doctor.network_error("Refused (approval record does not match)")
