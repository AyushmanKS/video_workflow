import json

from pipeline import lint, perfreport, pkglint, schedule


def script(last):
    sc = {"narration": "One two three four five six seven.", "keywords": [], "visual": "v"}
    scenes = [dict(sc) for _ in range(9)] + [dict(sc, narration=last)]
    return {"scenes": scenes, "sources": [{"ref": "VR 1.1.1", "edition": "vulgate"}], "edition": "vulgate"}


def test_engagement_question_warns_only_without_question():
    rules = lambda s: [f["rule"] for f in lint.lint_script(s, "en")["findings"]]
    assert "engagement_question" in rules(script("And so the story ends."))
    assert "engagement_question" not in rules(script("What did Agni create?"))


def test_ig_rotation_shifts_one_slot_per_episode():
    a, b = schedule.ig_rotation(16), schedule.ig_rotation(17)
    slots = json.loads((schedule.PROFILES / "ig_rotation.json").read_text())["slots_ist"]
    assert sorted(a.values()) == sorted(slots) == sorted(b.values())
    assert all(slots.index(b[k]) == (slots.index(a[k]) + 1) % len(slots) for k in a)
    assert schedule.ig_rotation(5) == a


def test_package_lint_flags_buried_question(tmp_path, monkeypatch):
    monkeypatch.setattr(pkglint, "CONTENT", tmp_path)
    d = tmp_path / "C9999" / "en"
    d.mkdir(parents=True)
    pub = {"youtube": {"title": "The Weapons That Bowed | Ramayana Ep 6", "tags": ["Ramayana"], "pinned_comment": "Next episode tomorrow"},
           "instagram": {"caption": "A story line\nAnother line\nWhat did Rama receive?"}}
    (d / "publish.json").write_text(json.dumps(pub))
    rules = {f["rule"] for f in pkglint.check("C9999", "en", 6)}
    assert {"ig_question", "ig_episode", "ig_first_comment", "yt_title_search", "yt_first_comment"} <= rules
    pub = {"youtube": {"title": "Vishvamitra's Weapons Bowed to Rama | Ramayana Ep 6", "tags": ["Vishvamitra", "Ramayana"], "pinned_comment": "What did Rama receive? 👇"},
           "instagram": {"caption": "The weapons bowed to Rama. What did he receive?\nEp 6 · RAMAYANA in chalk · new episode daily", "first_comment": "What did Rama receive?"}}
    (d / "publish.json").write_text(json.dumps(pub))
    assert pkglint.check("C9999", "en", 6) == []


def test_summary_from_minimal_dataset():
    post = lambda ep, plat, views, dur, lang="en": {"platform": plat, "episode": ep, "lang": lang, "content": f"C{ep:04d}", "published": "2026-11-20T18:00",
                                                     "age_h": 48.0, "views": views, "views_24h": views, "age_24h": 24.0, "reach": views if plat == "Instagram" else None,
                                                     "likes": 5, "comments": 0, "shares": 1, "saves": 1 if plat == "Instagram" else None, "interactions": 7,
                                                     "watch_h": 1.0, "avg_watch_s": 14.0, "duration_s": dur, "watch_ratio": round(14.0 / dur, 3),
                                                     "yt_avg_view_pct": None, "slot_ist": "21:00", "title": "T", "engine": 2, "hook_seconds": 2.5,
                                                     "hook_type": "contradiction", "title_pattern": "statement"}
    posts = [post(e, "Instagram", 1000 * e, 90 if e < 4 else 52) for e in range(1, 7)] + [post(e, "YouTube", 10, 90 if e < 4 else 52) for e in range(1, 7)]
    ds = {"posts": posts, "titles": {}, "languages": [], "sources": [], "curves": [], "longform": [], "pending": [], "episode_numbers": list(range(1, 7))}
    eps = []
    for P in ("Instagram", "YouTube"):
        for e in range(1, 7):
            p = next(x for x in posts if x["platform"] == P and x["episode"] == e)
            eps.append({**p, "views_24h": p["views"], "engagement_rate": 0.007, "share_save_rate": 0.002, "engine": "Chalk, short cut"})
    ds["episodes"] = eps
    s = perfreport.summarize(ds, [{"date": "2026-11-20", "platform": "Instagram", "followers": 10}, {"date": "2026-11-26", "platform": "Instagram", "followers": 30}])
    assert s["totals"]["ig_views"] == 21000
    assert s["duration"]["short_ratio"] > s["duration"]["long_ratio"]
    assert s["best_24h"]["episode"] == 6
    assert s["followers"]["Instagram"]["last"]["followers"] == 30
