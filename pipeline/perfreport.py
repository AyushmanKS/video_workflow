import html as htmlmod
import io
import json
import re
import shutil
import statistics as st
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import CONTENT, DATA, db

IST = timezone(timedelta(hours=5, minutes=30))
REPORTS = DATA / "reports"
FOLLOWERS = REPORTS / "follower_history.json"
CHROME = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
          "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
ENGINE = {1: "Chalk, long cut", 2: "Chalk, short cut", 3: "Chalk puppet"}
LANG_NAMES = {"en": "English", "hi": "Hindi", "te": "Telugu", "mr": "Marathi", "gu": "Gujarati"}
SOURCE_NAMES = {"YT_SEARCH": "YouTube search", "SHORTS": "Shorts feed", "SUBSCRIBER": "Subscriber feeds", "EXT_URL": "Outside links", "PLAYLIST": "Playlists",
                "YT_OTHER_PAGE": "Other YouTube pages", "NO_LINK_OTHER": "Direct or unknown", "RELATED_VIDEO": "Suggested videos", "YT_CHANNEL": "Channel page",
                "NOTIFICATION": "Notifications", "END_SCREEN": "End screens", "HASHTAGS": "Hashtag pages"}
REFRESH_AFTER_H = 1.0
SHORT_MAX_S = 60


def now_ist():
    return datetime.now(IST)


def episode_map():
    out = {}
    for m in sorted(CONTENT.glob("C*/manifest.json")):
        try:
            d = json.loads(m.read_text())
        except ValueError:
            continue
        out[m.parent.name] = {"episode": d.get("episode"), "format": d.get("format", "short"), "series": d.get("series", ""), "style": d.get("style")}
    return out


def collect():
    emap = episode_map()
    rows = []
    with db.connect() as con:
        cols = [d[1] for d in con.execute("pragma table_info(features)")]
        feat = {r[0]: dict(zip(cols, r)) for r in con.execute("select * from features")}
        for p in con.execute("select id, variant_id, platform, published_at, scheduled_for, slot, metadata from publications").fetchall():
            pid, vid, plat, pub, sched, slot, meta = tuple(p)
            cid, _, lang = vid.partition("-")
            snaps, latest = {}, None
            for label, cap, m, age in con.execute("select label, captured_at, metrics, age_h from analytics_snapshots where publication_id=? order by captured_at", (pid,)):
                s = {"age_h": age, "captured_at": cap, "m": json.loads(m)}
                snaps[label] = s
                latest = s
            md = json.loads(meta or "{}")
            y = md.get("youtube")
            if isinstance(y, str):
                try:
                    y = json.loads(y)
                except ValueError:
                    y = {}
            e = emap.get(cid, {})
            rows.append({"variant": vid, "content": cid, "lang": lang, "platform": plat, "published_at": pub, "scheduled_for": sched, "slot": slot,
                         "title": (y or {}).get("title", "") if isinstance(y, dict) else "", "episode": e.get("episode"), "format": e.get("format", "short"),
                         "series": e.get("series", ""), "features": feat.get(vid, {}), "snaps": snaps, "latest": latest})
    return rows


def last_capture():
    with db.connect() as con:
        r = con.execute("select max(captured_at) from analytics_snapshots").fetchone()
    return datetime.fromisoformat(r[0]) if r and r[0] else None


def refresh(force=False, log=print):
    from . import analytics

    last = last_capture()
    if not force and last and now_ist() - last < timedelta(hours=REFRESH_AFTER_H):
        log(f"snapshots are fresh (last {last.isoformat(timespec='minutes')})")
        return 0
    done, errors = analytics.snapshot_due(force=True, platforms=("youtube", "instagram"))
    for v, plat, err in errors:
        log(f"snapshot error {v} {plat}: {err}")
    log(f"refreshed {len(done)} snapshots, {len(errors)} errors")
    return len(done)


def ig_metrics(m):
    i = m.get("insights", {})
    return {"views": i.get("views", 0) or 0, "reach": i.get("reach", 0) or 0, "likes": i.get("likes", 0) or 0, "comments": i.get("comments", 0) or 0,
            "shares": i.get("shares", 0) or 0, "saves": i.get("saved", 0) or 0, "avg_watch_s": round((i.get("ig_reels_avg_watch_time") or 0) / 1000, 2),
            "watch_h": round((i.get("ig_reels_video_view_total_time") or 0) / 3.6e6, 3), "analytics_views": i.get("views", 0) or 0, "avg_pct": None}


def yt_metrics(m):
    t = (m.get("totals_to_date") or [{}])[0] if m.get("totals_to_date") else {}
    pc = m.get("public_counters") or {}
    return {"views": max(t.get("views", 0) or 0, int(pc.get("viewCount") or 0)), "reach": None,
            "likes": max(t.get("likes", 0) or 0, int(pc.get("likeCount") or 0)), "comments": max(t.get("comments", 0) or 0, int(pc.get("commentCount") or 0)),
            "shares": t.get("shares", 0) or 0, "saves": None, "avg_watch_s": t.get("averageViewDuration", 0) or 0,
            "watch_h": round((t.get("estimatedMinutesWatched") or 0) / 60, 3), "analytics_views": t.get("views", 0) or 0, "avg_pct": t.get("averageViewPercentage")}


def metrics(r, label=None):
    s = r["latest"] if label is None else r["snaps"].get(label)
    if not s:
        return None
    return ig_metrics(s["m"]) if r["platform"] == "instagram" else yt_metrics(s["m"])


def build(rows):
    shorts = [r for r in rows if r["format"] != "long" and r["episode"] and r["latest"]]
    posts = []
    for r in shorts:
        x = metrics(r)
        d24 = metrics(r, "24h")
        f = r["features"]
        dur = f.get("duration_s")
        inter = x["likes"] + x["comments"] + x["shares"] + (x["saves"] or 0)
        floor = 20 if r["platform"] == "instagram" else 5
        posts.append({"platform": "Instagram" if r["platform"] == "instagram" else "YouTube", "episode": r["episode"], "lang": r["lang"],
                      "content": r["content"], "published": (r["published_at"] or r["scheduled_for"] or "")[:16], "age_h": round(r["latest"]["age_h"] or 0, 1),
                      "views": x["views"], "views_24h": d24["views"] if d24 else None, "age_24h": round(r["snaps"]["24h"]["age_h"] or 0, 1) if "24h" in r["snaps"] else None,
                      "reach": x["reach"], "likes": x["likes"], "comments": x["comments"], "shares": x["shares"], "saves": x["saves"], "interactions": inter,
                      "watch_h": x["watch_h"], "avg_watch_s": x["avg_watch_s"], "duration_s": dur,
                      "watch_ratio": round(x["avg_watch_s"] / dur, 3) if dur and x["analytics_views"] >= floor else None,
                      "yt_avg_view_pct": round(x["avg_pct"], 1) if x["avg_pct"] and x["analytics_views"] >= 5 else None,
                      "slot_ist": f.get("slot_ist"), "title": r["title"], "engine": f.get("engine_version") or 1,
                      "hook_seconds": f.get("hook_seconds"), "hook_type": f.get("hook_type"), "title_pattern": f.get("title_pattern")})
    episodes_n = sorted({p["episode"] for p in posts})
    eps = []
    for P in ("Instagram", "YouTube"):
        for e in episodes_n:
            ps = [p for p in posts if p["platform"] == P and p["episode"] == e]
            if not ps:
                continue
            views = sum(p["views"] for p in ps)
            v24 = [p["views_24h"] for p in ps]
            wr = [p["watch_ratio"] for p in ps if p["watch_ratio"] is not None]
            en = next((p for p in ps if p["lang"] == "en"), ps[0])
            sv = sum((p["saves"] or 0) for p in ps)
            durs = [p["duration_s"] for p in ps if p["duration_s"]]
            eps.append({"platform": P, "episode": e, "content": en["content"], "published": min(p["published"] for p in ps)[:10], "age_h": min(p["age_h"] for p in ps),
                        "languages": len(ps), "views": views, "views_24h": sum(v24) if all(v is not None for v in v24) else None,
                        "age_24h": max((p["age_24h"] or 0) for p in ps) if all(v is not None for v in v24) else None,
                        "reach": sum(p["reach"] or 0 for p in ps) if P == "Instagram" else None, "likes": sum(p["likes"] for p in ps),
                        "comments": sum(p["comments"] for p in ps), "shares": sum(p["shares"] for p in ps), "saves": sv if P == "Instagram" else None,
                        "watch_h": round(sum(p["watch_h"] for p in ps), 2), "engagement_rate": round(sum(p["interactions"] for p in ps) / views, 4) if views else None,
                        "share_save_rate": round((sum(p["shares"] for p in ps) + sv) / views, 4) if views and P == "Instagram" else None,
                        "duration_s": round(st.mean(durs), 1) if durs else None,
                        "avg_watch_s": round(sum(p["avg_watch_s"] * p["views"] for p in ps) / views, 1) if views else None,
                        "watch_ratio": round(st.median(wr), 3) if wr else None, "engine": ENGINE.get(max(p["engine"] for p in ps), "Chalk"),
                        "hook_seconds": en["hook_seconds"], "hook_type": en["hook_type"] or "not tagged", "title_pattern": en["title_pattern"] or "–"})
    titles = {}
    for e in eps:
        for p in posts:
            if p["episode"] == e["episode"] and p["lang"] == "en" and p["title"]:
                titles.setdefault(e["episode"], re.sub(r"\s*[\U0001F300-\U0001FAFF]", "", p["title"].split(" | ")[0]).strip())
    langs = []
    for P in ("Instagram", "YouTube"):
        for L in LANG_NAMES:
            ps = [p for p in posts if p["platform"] == P and p["lang"] == L]
            if not ps:
                continue
            views = sum(p["views"] for p in ps)
            wr = [p["watch_ratio"] for p in ps if p["watch_ratio"] is not None]
            langs.append({"platform": P, "lang": L, "language": LANG_NAMES[L], "posts": len(ps), "views": views, "median_views": st.median(p["views"] for p in ps),
                          "engagement_rate": round(sum(p["interactions"] for p in ps) / views, 4) if views else None,
                          "median_watch_ratio": round(st.median(wr), 3) if wr else None,
                          "slots": sorted({p["slot_ist"] for p in ps if p["slot_ist"]})})
    src = {}
    for r in shorts:
        if r["platform"] == "youtube":
            for t in r["latest"]["m"].get("traffic_sources") or []:
                k = SOURCE_NAMES.get(t["insightTrafficSourceType"], t["insightTrafficSourceType"])
                a = src.setdefault(k, [0, 0])
                a[0] += t.get("views", 0) or 0
                a[1] += t.get("estimatedMinutesWatched", 0) or 0
    sources = sorted([{"source": k, "views": v[0], "minutes": v[1]} for k, v in src.items() if v[0]], key=lambda d: -d["views"])
    curves = []
    for r in shorts:
        if r["platform"] == "youtube" and r["latest"]["m"].get("retention"):
            curves.append({"video": f"Ep {r['episode']} {r['lang']} ({round(r['features'].get('duration_s') or 0)} s)",
                           "points": [(round(100 * p.get("elapsedVideoTimeRatio", 0), 1), round(100 * p.get("audienceWatchRatio", 0), 1)) for p in r["latest"]["m"]["retention"]]})
    longform = []
    for r in rows:
        if r["format"] == "long" and r["latest"]:
            x = metrics(r)
            longform.append({"content": r["content"], "lang": r["lang"], "platform": r["platform"], "age_h": round(r["latest"]["age_h"] or 0), "views": x["views"],
                             "likes": x["likes"], "watch_h": x["watch_h"]})
    pending = sorted({r["content"] for r in rows if r["format"] != "long" and r["episode"] and not r["latest"]})
    return {"posts": posts, "episodes": eps, "titles": titles, "languages": langs, "sources": sources, "curves": curves, "longform": longform,
            "pending": pending, "episode_numbers": episodes_n}


def parse_media_kits():
    out = []
    for f in sorted(REPORTS.glob("media-kit-*.md")):
        day = f.stem.replace("media-kit-", "")
        t = f.read_text()
        a = re.search(r"\|\s*Followers\s*\|\s*([\d,]+)\s*\|", t)
        b = re.search(r"\|\s*Subscribers\s*\|\s*([\d,]+)\s*\|", t)
        if a:
            out.append({"date": day, "platform": "Instagram", "followers": int(a.group(1).replace(",", "")), "basis": f"data/reports/{f.name}"})
        if b:
            out.append({"date": day, "platform": "YouTube", "followers": int(b.group(1).replace(",", "")), "basis": f"data/reports/{f.name}"})
    return out


def follower_history(live=True, log=print):
    hist = json.loads(FOLLOWERS.read_text()) if FOLLOWERS.exists() else []
    seen = {(h["date"], h["platform"]) for h in hist}
    for h in parse_media_kits():
        if (h["date"], h["platform"]) not in seen:
            hist.append(h)
            seen.add((h["date"], h["platform"]))
    if live:
        from . import mediakit

        today = now_ist().date().isoformat()
        stamp = now_ist().isoformat(timespec="minutes")
        try:
            ig = mediakit.lookup_instagram() or {}
        except Exception as ex:
            ig = {}
            log(f"instagram follower lookup failed: {type(ex).__name__}")
        try:
            yt = mediakit.lookup_youtube() or {}
        except Exception as ex:
            yt = {}
            log(f"youtube subscriber lookup failed: {type(ex).__name__}")
        for plat, v, basis in (("Instagram", ig.get("followers"), "Instagram Graph API followers_count"), ("YouTube", yt.get("subscribers"), "YouTube Data API subscriberCount")):
            if v is None:
                continue
            hist = [h for h in hist if not (h["date"] == today and h["platform"] == plat)]
            hist.append({"date": today, "platform": plat, "followers": int(v), "basis": f"{basis}, read {stamp}"})
    hist.sort(key=lambda h: (h["platform"], h["date"]))
    FOLLOWERS.parent.mkdir(parents=True, exist_ok=True)
    FOLLOWERS.write_text(json.dumps(hist, indent=1))
    return hist


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def summarize(ds, growth):
    posts, eps = ds["posts"], ds["episodes"]
    igp = [p for p in posts if p["platform"] == "Instagram"]
    ytp = [p for p in posts if p["platform"] == "YouTube"]
    IG = [e for e in eps if e["platform"] == "Instagram"]
    YT = [e for e in eps if e["platform"] == "YouTube"]

    def tot(ps, k):
        return sum(p[k] or 0 for p in ps)

    T = {"ig_posts": len(igp), "yt_posts": len(ytp), "ig_views": tot(igp, "views"), "ig_reach": tot(igp, "reach"), "ig_likes": tot(igp, "likes"),
         "ig_comments": tot(igp, "comments"), "ig_shares": tot(igp, "shares"), "ig_saves": tot(igp, "saves"), "ig_watch_h": round(tot(igp, "watch_h"), 1),
         "yt_views": tot(ytp, "views"), "yt_likes": tot(ytp, "likes"), "yt_comments": tot(ytp, "comments"), "yt_shares": tot(ytp, "shares"),
         "yt_watch_h": round(tot(ytp, "watch_h"), 1)}
    T["ig_interactions"] = T["ig_likes"] + T["ig_comments"] + T["ig_shares"] + T["ig_saves"]
    T["ig_engagement_rate"] = round(T["ig_interactions"] / T["ig_views"], 4) if T["ig_views"] else None
    allv = T["ig_views"] + T["yt_views"]
    T["ig_share_of_views"] = round(T["ig_views"] / allv, 3) if allv else None
    g = {}
    for h in growth:
        g.setdefault(h["platform"], []).append(h)
    fol = {P: {"first": v[0], "last": v[-1]} for P, v in g.items() if v}
    long_cut = [p for p in igp if p["duration_s"] and p["duration_s"] > SHORT_MAX_S]
    short_cut = [p for p in igp if p["duration_s"] and p["duration_s"] <= SHORT_MAX_S]
    dur = None
    if len(long_cut) >= 3 and len(short_cut) >= 3:
        dur = {"long_n": len(long_cut), "short_n": len(short_cut), "long_ratio": med(p["watch_ratio"] for p in long_cut), "short_ratio": med(p["watch_ratio"] for p in short_cut),
               "long_watch_s": med(p["avg_watch_s"] for p in long_cut if p["watch_ratio"] is not None), "short_watch_s": med(p["avg_watch_s"] for p in short_cut if p["watch_ratio"] is not None),
               "long_views": med(p["views"] for p in long_cut), "short_views": med(p["views"] for p in short_cut),
               "yt_long_pct": med(p["yt_avg_view_pct"] for p in ytp if p["duration_s"] and p["duration_s"] > SHORT_MAX_S),
               "yt_short_pct": med(p["yt_avg_view_pct"] for p in ytp if p["duration_s"] and p["duration_s"] <= SHORT_MAX_S),
               "yt_long_n": sum(1 for p in ytp if p["yt_avg_view_pct"] is not None and p["duration_s"] and p["duration_s"] > SHORT_MAX_S),
               "yt_short_n": sum(1 for p in ytp if p["yt_avg_view_pct"] is not None and p["duration_s"] and p["duration_s"] <= SHORT_MAX_S)}
    with24 = [e for e in IG if e["views_24h"] is not None]
    best24 = max(with24, key=lambda e: e["views_24h"]) if with24 else None
    worst24 = min(with24, key=lambda e: e["views_24h"]) if with24 else None
    later = [e for e in with24 if e["episode"] > min(ds["episode_numbers"]) + 1]
    best_recent = max(later, key=lambda e: e["views_24h"]) if later else None
    best_ret = max((e for e in IG if e["watch_ratio"] is not None), key=lambda e: e["watch_ratio"], default=None)
    worst_ret = min((e for e in IG if e["watch_ratio"] is not None), key=lambda e: e["watch_ratio"], default=None)
    ytbest = max(YT, key=lambda e: e["views"]) if YT else None
    ytworst = min(YT, key=lambda e: e["views"]) if YT else None
    yt_med = med(p["views"] for p in ytp)
    breakouts = [p for p in ytp if yt_med is not None and p["views"] >= max(10 * (yt_med or 1), 200)]
    ig_lang = sorted([l for l in ds["languages"] if l["platform"] == "Instagram"], key=lambda l: -l["median_views"])
    yt_lang = sorted([l for l in ds["languages"] if l["platform"] == "YouTube"], key=lambda l: -l["median_views"])
    srcsum = sum(s["views"] for s in ds["sources"])
    src_share = {s["source"]: round(s["views"] / srcsum, 3) for s in ds["sources"]} if srcsum else {}
    half = len(IG) // 2
    early, late = IG[:half], IG[half:]
    eng = {"early_eps": [e["episode"] for e in early], "late_eps": [e["episode"] for e in late],
           "early_rate": round(st.mean(e["engagement_rate"] for e in early if e["engagement_rate"] is not None), 4) if early else None,
           "late_rate": round(st.mean(e["engagement_rate"] for e in late if e["engagement_rate"] is not None), 4) if late else None,
           "likes_share": round(T["ig_likes"] / T["ig_interactions"], 3) if T["ig_interactions"] else None,
           "zero_comment_eps": [e["episode"] for e in IG if e["comments"] == 0]}
    igf = fol.get("Instagram")
    fpk = round(igf["last"]["followers"] / T["ig_views"] * 1000, 2) if igf and T["ig_views"] else None
    slot_confounded = all(len(l["slots"]) <= 2 for l in ig_lang) if ig_lang else False
    ratios = []
    for e in IG:
        y = next((x for x in YT if x["episode"] == e["episode"]), None)
        if y and y["views"]:
            ratios.append(round(e["views"] / y["views"], 1))
    drop = []
    if len(ds["episode_numbers"]) >= 6 and ig_lang:
        best = ig_lang[0]["median_views"] or 0
        ytm = {l["lang"]: l["median_views"] for l in yt_lang}
        low_yt = min(ytm.values()) if ytm else None
        for l in ig_lang[1:]:
            y = ytm.get(l["lang"])
            if best and l["posts"] >= 6 and l["median_views"] < 0.35 * best and (y is None or y < 10 or y == low_yt):
                drop.append({"lang": l["lang"], "language": l["language"], "ig_median": l["median_views"], "best_ig_median": best, "yt_median": y})
    lf = ds["longform"]
    return {"drop_candidates": drop, "generated": now_ist().isoformat(timespec="minutes"), "episodes": ds["episode_numbers"], "pending": ds["pending"], "totals": T, "followers": fol,
            "followers_per_1000_ig_views": fpk, "duration": dur, "best_24h": best24, "worst_24h": worst24, "best_recent_24h": best_recent,
            "best_retention": best_ret, "worst_retention": worst_ret, "yt_best": ytbest, "yt_worst": ytworst, "yt_median_views_per_short": yt_med,
            "yt_breakouts": breakouts, "ig_languages": ig_lang, "yt_languages": yt_lang, "yt_source_share": src_share, "engagement": eng,
            "slot_confounded_with_language": slot_confounded, "ig_to_yt_ratio_range": [min(ratios), max(ratios)] if ratios else None,
            "longform": {"videos": len(lf), "views": sum(x["views"] for x in lf), "max_age_h": max((x["age_h"] for x in lf), default=None)},
            "episodes_table": eps}


def fmt(v, d=0):
    if v is None:
        return "–"
    if isinstance(v, float) and d == 0:
        return f"{round(v):,}"
    return f"{v:,.{d}f}" if isinstance(v, float) else f"{v:,}"


def pct(v, d=1):
    return "–" if v is None else f"{v * 100:.{d}f}%"


def esc(t):
    t = htmlmod.escape(str(t))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)


def svg(fig, plt):
    b = io.StringIO()
    fig.savefig(b, format="svg", bbox_inches="tight")
    plt.close(fig)
    v = b.getvalue()
    return v[v.index("<svg"):]


def charts(ds, S, growth):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    INK, MUTED, GRID = "#1f2326", "#6b7178", "#e3e1dc"
    SAFFRON, TEAL, PLUM, SAND, RED = "#d9822b", "#2f7f86", "#7a4e8c", "#c9b48a", "#c46a5a"
    plt.rcParams.update({"font.family": "Helvetica", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True})
    IG = [e for e in ds["episodes"] if e["platform"] == "Instagram"]
    YT = [e for e in ds["episodes"] if e["platform"] == "YouTube"]
    C = {}
    x = [e["episode"] for e in IG]
    labels = [f"Ep {i}" for i in x]
    if IG:
        fig, ax = plt.subplots(figsize=(7.2, 2.3))
        top = max(e["views"] for e in IG)
        ax.bar(x, [e["views"] for e in IG], color=SAND, width=0.7, label="Total views to date")
        w = [e for e in IG if e["views_24h"] is not None]
        ax.plot([e["episode"] for e in w], [e["views_24h"] for e in w], "o-", color=SAFFRON, lw=1.6, ms=4, label="Views in first 24 h")
        for e in IG:
            ax.text(e["episode"], e["views"] + top * 0.015, f"{e['views']/1000:.1f}k", ha="center", va="bottom", fontsize=7, color=INK)
        groups = []
        for e in IG:
            if groups and groups[-1][0] == e["engine"]:
                groups[-1][2] = e["episode"]
            else:
                groups.append([e["engine"], e["episode"], e["episode"]])
        tint = [None, TEAL, PLUM, SAFFRON]
        for k, (name, a, b) in enumerate(groups):
            if tint[k % 4]:
                ax.axvspan(a - 0.5, b + 0.5, color=tint[k % 4], alpha=0.06, lw=0)
            ax.text((a + b) / 2, top * 1.1, name, ha="center", fontsize=7, color=MUTED)
        ax.set_ylim(0, top * 1.2)
        ax.set_xticks(x, labels)
        ax.set_ylabel("Views (all languages)")
        ax.legend(frameon=False, fontsize=7, loc="upper left", bbox_to_anchor=(0.18, 0.9))
        C["ig_views"] = svg(fig, plt)
        rr = [e for e in IG if e["watch_ratio"] is not None]
        if rr:
            fig, ax = plt.subplots(figsize=(7.2, 2.4))
            ax.bar(x, [e["duration_s"] or 0 for e in IG], color=GRID, width=0.6, label="Video length (s)")
            ax.set_ylabel("Video length (s)")
            ax2 = ax.twinx()
            ax2.plot([e["episode"] for e in rr], [e["watch_ratio"] * 100 for e in rr], "o-", color=TEAL, lw=1.8, ms=4, label="Median share watched (%)")
            ax2.plot([e["episode"] for e in rr], [e["avg_watch_s"] for e in rr], "s--", color=SAFFRON, lw=1.2, ms=3, label="Average seconds watched")
            for e in rr:
                ax2.text(e["episode"], e["watch_ratio"] * 100 + 1.5, f"{e['watch_ratio']*100:.0f}%", ha="center", fontsize=7, color=TEAL)
            ax2.set_ylim(0, max(45, max(e["watch_ratio"] * 100 for e in rr) + 8))
            ax2.spines["right"].set_visible(True)
            ax2.grid(False)
            ax.set_xticks(x, labels)
            h1, l1 = ax.get_legend_handles_labels()
            h2, l2 = ax2.get_legend_handles_labels()
            ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7, loc="upper right", ncol=3, bbox_to_anchor=(1, 1.16))
            C["retention"] = svg(fig, plt)
        fig, ax = plt.subplots(figsize=(7.2, 2.3))
        ax.bar([i - 0.2 for i in x], [(e["engagement_rate"] or 0) * 100 for e in IG], width=0.4, color=SAFFRON, label="Engagement rate (likes+comments+shares+saves ÷ views)")
        ax.bar([i + 0.2 for i in x], [(e["share_save_rate"] or 0) * 100 for e in IG], width=0.4, color=TEAL, label="Shares+saves ÷ views")
        ax.set_xticks(x, labels)
        ax.set_ylabel("% of views")
        ax.set_ylim(0, max(7, max((e["engagement_rate"] or 0) * 100 for e in IG) * 1.3))
        ax.legend(frameon=False, fontsize=7, loc="upper right")
        C["engagement"] = svg(fig, plt)
    if S["duration"] and S["duration"]["long_ratio"] is not None and S["duration"]["short_ratio"] is not None:
        d = S["duration"]
        fig, ax = plt.subplots(figsize=(3.5, 2.4))
        vals = [d["long_ratio"] * 100, d["short_ratio"] * 100]
        ax.bar([f"Over {SHORT_MAX_S} s\n({d['long_n']} Reels)", f"{SHORT_MAX_S} s or less\n({d['short_n']} Reels)"], vals, color=[SAND, TEAL], width=0.55)
        for i, v in enumerate(vals):
            ax.text(i, v + 0.8, f"{v:.0f}%", ha="center", fontsize=9, color=INK)
        ax.set_ylabel("Median share of Reel watched")
        ax.set_ylim(0, max(vals) * 1.3)
        C["duration"] = svg(fig, plt)
    if ds["curves"]:
        fig, ax = plt.subplots(figsize=(3.5, 2.4))
        for c, col in zip(ds["curves"][:4], (SAFFRON, TEAL, PLUM, SAND)):
            ax.plot([p[0] for p in c["points"]], [p[1] for p in c["points"]], color=col, lw=1.6, label=c["video"])
        ax.axvspan(0, 15, color=SAFFRON, alpha=0.08, lw=0)
        ax.set_xlabel("Point in the video (%)")
        ax.set_ylabel("Audience still watching (%)")
        ax.legend(frameon=False, fontsize=7)
        C["curve"] = svg(fig, plt)
    igl = S["ig_languages"]
    if igl:
        fig, ax = plt.subplots(figsize=(3.5, 2.3))
        names = [l["language"] for l in igl][::-1]
        vals = [l["median_views"] for l in igl][::-1]
        low = min(vals)
        ax.barh(names, vals, color=[RED if v == low and len(vals) > 2 else SAND for v in vals])
        for i, v in enumerate(vals):
            ax.text(v + max(vals) * 0.01, i, f"{v:,.0f}", va="center", fontsize=8)
        ax.set_xlabel("Median views per Reel")
        ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(vals) * 1.2)
        C["languages"] = svg(fig, plt)
    if ds["sources"]:
        fig, ax = plt.subplots(figsize=(3.5, 2.3))
        ss = ds["sources"][::-1]
        ax.barh([s["source"] for s in ss], [s["views"] for s in ss], color=TEAL)
        for i, s in enumerate(ss):
            ax.text(s["views"] + max(t["views"] for t in ss) * 0.01, i, f"{s['views']}", va="center", fontsize=8)
        ax.set_xlabel("YouTube views with known source")
        ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(s["views"] for s in ss) * 1.18)
        C["sources"] = svg(fig, plt)
    if growth:
        fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.1))
        for ax, P, col in ((axs[0], "Instagram", SAFFRON), (axs[1], "YouTube", TEAL)):
            pts = [h for h in growth if h["platform"] == P]
            if not pts:
                ax.set_visible(False)
                continue
            ax.plot([h["date"][5:] for h in pts], [h["followers"] for h in pts], "o-", color=col, lw=1.8)
            for h in pts:
                ax.text(h["date"][5:], h["followers"], f"  {h['followers']}", fontsize=8, va="bottom")
            ax.set_title(f"{P} {'followers' if P == 'Instagram' else 'subscribers'}", fontsize=9, color=INK, loc="left")
            ax.set_ylim(0, max(h["followers"] for h in pts) * 1.35 + 1)
        C["growth"] = svg(fig, plt)
    if IG and YT:
        fig, ax = plt.subplots(figsize=(7.2, 2.2))
        ax.bar([i - 0.2 for i in x], [e["views"] for e in IG], width=0.4, color=SAFFRON, label="Instagram")
        yv = {e["episode"]: e["views"] for e in YT}
        ax.bar([i + 0.2 for i in x], [max(yv.get(i, 0), 0.8) for i in x], width=0.4, color=TEAL, label="YouTube")
        ax.set_yscale("log")
        ax.set_xticks(x, labels)
        ax.set_ylabel("Views (log scale)")
        ax.legend(frameon=False, fontsize=7, loc="upper left")
        C["platforms"] = svg(fig, plt)
    return C


def ep_table(rows, plat, titles):
    head = ("<tr><th>Ep</th><th>Title (English)</th><th>Published</th><th>Age</th><th>Views</th><th>First 24 h</th>"
            + ("<th>Reach</th>" if plat == "Instagram" else "") + "<th>Likes</th><th>Comm.</th><th>Shares</th>"
            + ("<th>Saves</th>" if plat == "Instagram" else "") + "<th>Watch h</th><th>Eng.</th><th>Watched</th></tr>")
    hi = max(r["views"] for r in rows)
    lo = min(r["views"] for r in rows)
    out = [head]
    for r in rows:
        cls = ' class="best"' if r["views"] == hi else (' class="worst"' if r["views"] == lo else "")
        out.append(f"<tr{cls}><td>{r['episode']}</td><td class='t title'>{esc(titles.get(r['episode'], ''))}</td><td>{r['published'][5:]}</td><td>{fmt(r['age_h'])} h</td>"
                   f"<td><b>{fmt(r['views'])}</b></td><td>{fmt(r['views_24h'])}</td>" + (f"<td>{fmt(r['reach'])}</td>" if plat == "Instagram" else "")
                   + f"<td>{fmt(r['likes'])}</td><td>{fmt(r['comments'])}</td><td>{fmt(r['shares'])}</td>" + (f"<td>{fmt(r['saves'])}</td>" if plat == "Instagram" else "")
                   + f"<td>{r['watch_h']:.1f}</td><td>{pct(r['engagement_rate'])}</td><td>{pct(r['watch_ratio'], 0)}</td></tr>")
    return "<table class='num'>" + "".join(out) + "</table>"


def lang_table(S):
    yt = {l["lang"]: l for l in S["yt_languages"]}
    out = ["<tr><th>Language</th><th>IG times (IST)</th><th>IG Reels</th><th>IG views</th><th>IG median</th><th>IG eng.</th><th>IG watched</th><th>YT views</th><th>YT median</th></tr>"]
    for l in S["ig_languages"]:
        b = yt.get(l["lang"], {})
        out.append(f"<tr><td>{l['language']}</td><td class='t'>{', '.join(l['slots'])}</td><td>{l['posts']}</td><td>{fmt(l['views'])}</td><td><b>{fmt(l['median_views'])}</b></td>"
                   f"<td>{pct(l['engagement_rate'])}</td><td>{pct(l['median_watch_ratio'], 0)}</td><td>{fmt(b.get('views'))}</td><td>{fmt(b.get('median_views'))}</td></tr>")
    return "<table class='num'>" + "".join(out) + "</table>"


def feat_table(IG):
    out = ["<tr><th>Ep</th><th>Length</th><th>Hook spoken</th><th>Hook type</th><th>Title form</th><th>Look</th><th>IG first 24 h</th><th>IG watched</th><th>IG eng.</th></tr>"]
    for r in IG:
        out.append(f"<tr><td>{r['episode']}</td><td>{fmt(r['duration_s'])} s</td><td>{fmt(r['hook_seconds'], 1) if r['hook_seconds'] else '–'} s</td><td class='t'>{esc(r['hook_type'])}</td>"
                   f"<td>{esc(r['title_pattern'])}</td><td class='t'>{esc(r['engine'])}</td><td>{fmt(r['views_24h'])}</td><td>{pct(r['watch_ratio'], 0)}</td><td>{pct(r['engagement_rate'])}</td></tr>")
    return "<table class='num'>" + "".join(out) + "</table>"


def bullets(items):
    return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in items if i) + "</ul>" if items else ""


def auto_sections(S, ds):
    T = S["totals"]
    eps = S["episodes"]
    span = f"Episodes {eps[0]}–{eps[-1]}" if len(eps) > 1 else f"Episode {eps[0]}"
    d = S["duration"]
    out = {"span": span}
    lead = []
    if T["ig_share_of_views"] is not None:
        winner = "Instagram" if T["ig_share_of_views"] >= 0.5 else "YouTube"
        lead.append(f"**{winner} delivered {pct(max(T['ig_share_of_views'], 1 - T['ig_share_of_views']), 0)} of all views** "
                    f"({fmt(T['ig_views'])} on Instagram, {fmt(T['yt_views'])} on YouTube).")
    if S["best_recent_24h"]:
        b = S["best_recent_24h"]
        lead.append(f"Best recent episode on Instagram: Episode {b['episode']}, {fmt(b['views_24h'])} views in its first 24 hours and {pct(b['watch_ratio'], 0)} watched.")
    if d and d["long_ratio"] is not None and d["short_ratio"] is not None:
        lead.append(f"Reels of {SHORT_MAX_S} s or less are watched to a median {pct(d['short_ratio'], 0)} against {pct(d['long_ratio'], 0)} for longer ones.")
    e = S["engagement"]
    lead.append(f"{T['ig_comments']} comments across {T['ig_posts']} Reels; about {S['followers_per_1000_ig_views']} new followers per 1,000 Instagram views."
                if S["followers_per_1000_ig_views"] is not None else f"{T['ig_comments']} comments across {T['ig_posts']} Reels.")
    if S["yt_breakouts"]:
        b = max(S["yt_breakouts"], key=lambda p: p["views"])
        lead.append(f"YouTube breakout: Episode {b['episode']} in {LANG_NAMES.get(b['lang'], b['lang'])} reached {fmt(b['views'])} views in {fmt(b['age_h'])} hours, "
                    f"against a median of {fmt(S['yt_median_views_per_short'])} per Short.")
    out["lead"] = lead
    ret = []
    if d:
        lo_s, hi_s = sorted([d['short_watch_s'] or 0, d['long_watch_s'] or 0])
        ret.append(f"People give a Reel about {fmt(lo_s, 1)}–{fmt(hi_s, 1)} seconds whatever its length (median average watch "
                   f"{fmt(d['long_watch_s'], 1)} s on longer cuts, {fmt(d['short_watch_s'], 1)} s on shorter ones), so a shorter Reel keeps a larger share of its audience to the payoff.")
        if d["yt_short_pct"] is not None and d["yt_long_pct"] is not None:
            ret.append(f"On YouTube the median average view percentage is {d['yt_short_pct']:.0f}% for Shorts of {SHORT_MAX_S} s or less against {d['yt_long_pct']:.0f}% for longer ones "
                       f"({d['yt_short_n']} and {d['yt_long_n']} Shorts with Analytics data).")
    if S["best_retention"]:
        ret.append(f"Highest share watched: Episode {S['best_retention']['episode']} ({pct(S['best_retention']['watch_ratio'], 0)}); lowest: Episode {S['worst_retention']['episode']} "
                   f"({pct(S['worst_retention']['watch_ratio'], 0)}).")
    ret.append("Neither API reports a completion rate for Reels or Shorts; the share watched (average seconds watched ÷ length) is the closest measure.")
    out["retention"] = ret
    eng = []
    if e["early_rate"] is not None and e["late_rate"] is not None:
        eng.append(f"Engagement rate averaged {pct(e['early_rate'])} on Episodes {e['early_eps'][0]}–{e['early_eps'][-1]} and {pct(e['late_rate'])} on Episodes {e['late_eps'][0]}–{e['late_eps'][-1]}.")
    if e["likes_share"] is not None:
        eng.append(f"Likes make up {pct(e['likes_share'], 0)} of Instagram interactions; comments total {T['ig_comments']} on Instagram and {T['yt_comments']} on YouTube.")
    if e["zero_comment_eps"]:
        eng.append(f"Episodes with no Instagram comments: {', '.join(str(x) for x in e['zero_comment_eps'])}.")
    eng.append(f"Saves ({fmt(T['ig_saves'])}) and shares ({fmt(T['ig_shares'])}) are the signals Instagram weighs most when showing Reels to new people.")
    out["engagement"] = eng
    plat = []
    if S["ig_to_yt_ratio_range"]:
        lo, hi = S["ig_to_yt_ratio_range"]
        plat.append(f"Per episode, Instagram views were {lo:.0f} to {hi:.0f} times YouTube's.")
    ss = S["yt_source_share"]
    if ss:
        top = sorted(ss.items(), key=lambda kv: -kv[1])
        plat.append("YouTube views by source: " + ", ".join(f"{k} {pct(v, 0)}" for k, v in top[:4]) + ".")
        if ss.get("Shorts feed", 0) < 0.3:
            plat.append("Under 30% of YouTube views come from the Shorts feed, so YouTube is not yet testing the Shorts widely with new viewers.")
    plat.append(f"Watch time: {fmt(T['ig_watch_h'], 1)} h on Instagram, {fmt(T['yt_watch_h'], 1)} h on YouTube.")
    if S["longform"]["videos"]:
        plat.append(f"Long-form: {S['longform']['videos']} videos, {fmt(S['longform']['views'])} views in total after up to {fmt(S['longform']['max_age_h'])} hours.")
    out["platforms"] = plat
    grow = []
    for P, v in S["followers"].items():
        grow.append(f"{P}: {v['first']['followers']} on {v['first']['date']} → {v['last']['followers']} on {v['last']['date']}.")
    if S["followers_per_1000_ig_views"] is not None:
        grow.append(f"About {S['followers_per_1000_ig_views']} Instagram followers per 1,000 Instagram views to date.")
    out["growth"] = grow
    best = []
    if S["best_24h"]:
        best.append(f"**Best first day (Instagram):** Episode {S['best_24h']['episode']}, {fmt(S['best_24h']['views_24h'])} views in 24 h.")
    if S["best_recent_24h"] and S["best_recent_24h"] is not S["best_24h"]:
        best.append(f"**Best recent (Instagram):** Episode {S['best_recent_24h']['episode']}, {fmt(S['best_recent_24h']['views_24h'])} views in 24 h ({fmt(S['best_recent_24h']['views'])} so far).")
    if S["worst_24h"]:
        best.append(f"**Weakest first day (Instagram):** Episode {S['worst_24h']['episode']}, {fmt(S['worst_24h']['views_24h'])} views in 24 h.")
    if S["yt_best"]:
        best.append(f"**Best on YouTube:** Episode {S['yt_best']['episode']} ({fmt(S['yt_best']['views'])} views); **weakest:** Episode {S['yt_worst']['episode']} ({fmt(S['yt_worst']['views'])}).")
    out["best"] = best
    lang = []
    if S["ig_languages"]:
        top, low = S["ig_languages"][0], S["ig_languages"][-1]
        lang.append(f"{top['language']} leads Instagram with a median {fmt(top['median_views'])} views per Reel; {low['language']} trails at {fmt(low['median_views'])} "
                    f"({pct(low['median_watch_ratio'], 0)} watched).")
    active = json.loads((Path(__file__).resolve().parent.parent / "profiles" / "languages_active.json").read_text()).get("active", []) if (Path(__file__).resolve().parent.parent / "profiles" / "languages_active.json").exists() else []
    for c in S.get("drop_candidates", []):
        state = "already dropped" if active and c["lang"] not in active else "drop candidate under the owner's language rule"
        lang.append(f"**{c['language']}: {state}** — Instagram median {fmt(c['ig_median'])} views against {fmt(c['best_ig_median'])} for the best language; YouTube median {fmt(c['yt_median'])}.")
    if S["slot_confounded_with_language"]:
        lang.append("Each language has posted at the same one or two times, so publish time and language cannot yet be separated.")
    out["languages"] = lang
    return out


def notes_path(day=None):
    return REPORTS / f"perf-notes-{day or now_ist().date().isoformat()}.json"


def render(ds, S, growth, notes, out_pdf):
    C = charts(ds, S, growth)
    A = auto_sections(S, ds)
    T = S["totals"]
    IG = [e for e in ds["episodes"] if e["platform"] == "Instagram"]
    YT = [e for e in ds["episodes"] if e["platform"] == "YouTube"]
    fig = lambda k, cap: f"<figure>{C[k]}<figcaption>{esc(cap)}</figcaption></figure>" if k in C else ""
    fi = S["followers"].get("Instagram")
    fy = S["followers"].get("YouTube")
    tiles = [(fmt(T["ig_views"]), "Instagram views", f"{T['ig_posts']} Reels"), (fmt(T["yt_views"]), "YouTube views", f"{T['yt_posts']} Shorts"),
             (f"{fmt(T['ig_watch_h'])} h", "Instagram watch time", f"vs {fmt(T['yt_watch_h'], 1)} h on YouTube")]
    if fi:
        tiles.append((f"{fi['first']['followers']} → {fi['last']['followers']}", "Instagram followers", f"{fi['first']['date'][5:]} → {fi['last']['date'][5:]}"))
    if fy:
        tiles.append((f"{fy['first']['followers']} → {fy['last']['followers']}", "YouTube subscribers", f"{fy['first']['date'][5:]} → {fy['last']['date'][5:]}"))
    tiles.append((pct(T["ig_engagement_rate"]), "Instagram engagement", "interactions ÷ views"))
    tiles_html = "".join(f"<div><span>{a}</span>{b}<small>{c}</small></div>" for a, b, c in tiles)
    verdict = notes.get("verdict") or A["lead"]
    recs = notes.get("recommendations") or []
    plan = notes.get("plan") or {}
    rec_html = ""
    if recs:
        rec_html = "<table class='rec'><tr><th>Decision</th><th>Why (evidence)</th><th>Confidence</th></tr>" + "".join(
            f"<tr><td>{esc(r.get('decision', ''))}</td><td>{esc(r.get('evidence', ''))}</td><td>{esc(r.get('confidence', ''))}</td></tr>" for r in recs) + "</table>"
    plan_html = ""
    if plan.get("rows"):
        plan_html = f"<h3>{esc(plan.get('title', 'Plan for the next episodes'))}</h3><table class='rec'><tr><th>Area</th><th>Plan</th><th>Target</th></tr>" + "".join(
            f"<tr><td>{esc(r.get('area', ''))}</td><td>{esc(r.get('plan', ''))}</td><td>{esc(r.get('target', ''))}</td></tr>" for r in plan["rows"]) + "</table>"
        plan_html += "<p class='note'>Targets are goals set from current medians, not forecasts.</p>"
    missing = "<p class='note'>Analyst notes were not provided for this run, so this section lists only the computed findings.</p>"
    gen = datetime.fromisoformat(S["generated"])
    last = last_capture()
    first_pub = min((e["published"] for e in ds["episodes"]), default="")
    css = (Path(__file__).parent / "perfreport.css").read_text()
    body = f"""
<section class="cover">
<div class="kicker">Chalk Tales · performance report</div>
<h1>{A['span']}<br>performance review</h1>
<p class="sub">Instagram and YouTube, {first_pub} to {gen.date().isoformat()}. Every figure comes from the studio's analytics database{', refreshed from both platforms on ' + last.strftime('%d %b %Y at %H:%M IST') if last else ''}.</p>
<div class="tiles">{tiles_html}</div>
<div class="verdict"><h3>The short version</h3>{''.join(f'<p>{esc(v)}</p>' for v in verdict)}</div>
</section>
<section><h2><i>1</i>Overall performance</h2>
<table class="num wide"><tr><th>Metric (lifetime to {gen.strftime('%d %b')})</th><th>Instagram</th><th>YouTube</th></tr>
<tr><td>Posts</td><td>{T['ig_posts']} Reels</td><td>{T['yt_posts']} Shorts</td></tr>
<tr><td>Views</td><td><b>{fmt(T['ig_views'])}</b></td><td><b>{fmt(T['yt_views'])}</b></td></tr>
<tr><td>Accounts reached (sum per Reel; one person can count on several Reels)</td><td>{fmt(T['ig_reach'])}</td><td>not reported for Shorts</td></tr>
<tr><td>Impressions</td><td colspan="2">Neither API reports impressions for Reels or Shorts; views are the closest measure.</td></tr>
<tr><td>Likes</td><td>{fmt(T['ig_likes'])}</td><td>{fmt(T['yt_likes'])}</td></tr>
<tr><td>Comments</td><td>{fmt(T['ig_comments'])}</td><td>{fmt(T['yt_comments'])}</td></tr>
<tr><td>Shares</td><td>{fmt(T['ig_shares'])}</td><td>{fmt(T['yt_shares'])}</td></tr>
<tr><td>Saves</td><td>{fmt(T['ig_saves'])}</td><td>not reported</td></tr>
<tr><td>Watch time</td><td>{fmt(T['ig_watch_h'], 1)} h</td><td>{fmt(T['yt_watch_h'], 1)} h (YouTube Analytics, 2–3 days behind)</td></tr>
<tr><td>Followers / subscribers now</td><td>{fi['last']['followers'] if fi else '–'}</td><td>{fy['last']['followers'] if fy else '–'}</td></tr></table>
</section>
<section><h2><i>2</i>Episode by episode</h2>
{fig('ig_views', 'Instagram views per episode, all languages combined, shaded by look. Older episodes have had more days to collect views; the orange line (first 24 hours) is the fair comparison.')}
<h3>Instagram</h3>{ep_table(IG, 'Instagram', ds['titles']) if IG else ''}
<h3>YouTube</h3>{ep_table(YT, 'YouTube', ds['titles']) if YT else ''}
<h4>Best and worst</h4>{bullets(A['best'])}
</section>
<section><h2><i>3</i>Audience retention</h2>
{fig('retention', 'Instagram, median across languages: share of each Reel watched, average seconds watched and video length.')}
<div class="cols"><div>{fig('duration', 'Median share watched by Reel length.')}</div><div>{fig('curve', 'YouTube retention curves (YouTube only returns them once a video has enough views).')}</div></div>
{bullets(A['retention'])}
</section>
<section><h2><i>4</i>Engagement</h2>
{fig('engagement', 'Instagram engagement per episode.')}
{bullets(A['engagement'])}
</section>
<section><h2><i>5</i>Instagram vs YouTube</h2>
{fig('platforms', 'Views per episode on each platform (log scale: each gridline is ten times the last).')}
<div class="cols"><div>{fig('sources', 'Where YouTube views came from (YouTube Analytics).')}</div><div>{bullets(A['platforms'])}</div></div>
</section>
<section><h2><i>6</i>Content patterns</h2>
{feat_table(IG) if IG else ''}
{bullets(notes.get('content_insights') or [])}
<div class="cols lang"><div><h3>By language</h3>{lang_table(S)}{bullets(A['languages'])}</div>{fig('languages', 'Median Instagram views per Reel by language.')}</div>
</section>
<section><h2><i>7</i>Growth</h2>
{fig('growth', 'Follower and subscriber counts recorded by the pipeline.')}
{bullets(A['growth'] + (notes.get('growth') or []))}
</section>
<section><h2><i>8</i>Recommendations</h2>
{rec_html or missing}
</section>
<section><h2><i>9</i>Overall assessment and next episodes</h2>
{''.join(f'<p>{esc(p)}</p>' for p in (notes.get('assessment') or [])) or missing}
{plan_html}
</section>
<section class="notes"><h2>Data notes</h2>
<ul><li>Source: <code>data/studio.db</code> (publications, analytics_snapshots, features); followers from <code>data/reports/follower_history.json</code> (live API reads and media-kit snapshots).</li>
<li>Episodes are of different ages; comparisons between episodes use the first-24-hour snapshot where one exists. A "24 h" snapshot can be taken up to 12 hours early.</li>
<li>Instagram reach is summed per Reel, so it is not a count of unique people.</li>
<li>YouTube views use the public counter where it is ahead of YouTube Analytics, which runs 2–3 days behind; watch time, share watched and traffic sources come from Analytics only.</li>
<li>Findings resting on fewer than six comparable posts per group are directional, not proof.</li>
{''.join(f'<li>Published but not yet measured: {", ".join(S["pending"])}.</li>' for _ in [0] if S['pending'])}
{''.join(f'<li>{esc(n)}</li>' for n in (notes.get('data_notes') or []))}</ul>
</section>"""
    html = f"<!doctype html><html><head><meta charset='utf-8'><title>Chalk Tales performance review</title><style>{css}</style></head><body>{body}</body></html>"
    hp = out_pdf.with_suffix(".html")
    hp.write_text(html)
    chrome = next((c for c in CHROME if Path(c).exists()), None) or shutil.which("google-chrome") or shutil.which("chromium")
    if not chrome:
        raise SystemExit(f"performance: no Chrome, Chromium or Edge found to print the PDF; the HTML is at {hp}")
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", hp.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    hp.unlink(missing_ok=True)
    return out_pdf


def run(do_refresh=True, force=False, notes_file=None, open_finder=True, summary_only=False, log=print):
    if do_refresh:
        refresh(force=force, log=log)
    rows = collect()
    ds = build(rows)
    if not ds["posts"]:
        raise SystemExit("performance: no published posts with snapshots yet")
    growth = follower_history(live=True, log=log)
    S = summarize(ds, growth)
    day = now_ist().date().isoformat()
    sp = REPORTS / f"perf-summary-{day}.json"
    sp.write_text(json.dumps(S, indent=1, ensure_ascii=False, default=str))
    log(f"summary: {sp}")
    if summary_only:
        return sp, None
    nf = Path(notes_file) if notes_file else notes_path(day)
    notes = json.loads(nf.read_text()) if nf.exists() else {}
    log(f"analyst notes: {nf if nf.exists() else 'none (computed findings only)'}")
    eps = S["episodes"]
    span = f"ep{eps[0]:02d}-{eps[-1]:02d}" if eps else "all"
    pdf = REPORTS / f"performance-{span}-{day}.pdf"
    render(ds, S, growth, notes, pdf)
    log(f"pdf: {pdf}")
    if open_finder:
        subprocess.run(["open", "-R", str(pdf)], check=False)
    return sp, pdf
