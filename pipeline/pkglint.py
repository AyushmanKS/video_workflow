import json
import re

from . import CONTENT

EN_WEAK_START = {"the", "a", "an", "who", "how", "why", "when", "what", "her", "his", "their", "this", "that", "when", "one", "and"}
GENERIC_TAGS = {"ramayana", "ramayan", "valmiki ramayana", "shorts", "chalk tales", "bala kanda", "ayodhya kanda", "mythology", "hindu mythology"}
FOLD = 125


def finding(rule, level, msg):
    return {"rule": rule, "level": level, "msg": msg}


def lines(text):
    return [l.strip() for l in (text or "").splitlines() if l.strip()]


def check(cid, lang, episode=None):
    path = CONTENT / cid / lang / "publish.json"
    if not path.exists():
        return [finding("publish_json", "fail", f"{path} is missing")]
    d = json.loads(path.read_text())
    yt, ig = d.get("youtube") or {}, d.get("instagram") or {}
    f = []
    cap = lines(ig.get("caption"))
    if not cap:
        f.append(finding("ig_caption", "fail", "Instagram caption is empty"))
    else:
        if len(cap[0]) > FOLD:
            f.append(finding("ig_first_line", "warn", f"first caption line is {len(cap[0])} chars; Instagram folds at about {FOLD}"))
        if not any(re.search(r"[?？]", l) for l in cap[:2]):
            f.append(finding("ig_question", "warn", "no question in the first two caption lines; put the episode's engagement question there (it is hidden behind 'more' further down)"))
        if episode is not None and not any(re.search(rf"(?<!\d){episode}(?!\d)", l) for l in cap[:3]):
            f.append(finding("ig_episode", "warn", f"episode number {episode} is not in the first three caption lines (series habit: 'Ep {episode} · new episode daily')"))
    if not (ig.get("first_comment") or "").strip():
        f.append(finding("ig_first_comment", "warn", "instagram.first_comment is empty; give the question to post as the first comment right after the Reel goes live"))
    title = (yt.get("title") or "").strip()
    if title:
        head = title.split("|")[0].strip()
        first = re.sub(r"[^\w']", "", head.split()[0]).lower() if head.split() else ""
        tags = [t for t in (yt.get("tags") or []) if t.lower() not in GENERIC_TAGS]
        named = any(t.lower() in head[:40].lower() for t in tags)
        if lang == "en" and first in EN_WEAK_START and not named:
            f.append(finding("yt_title_search", "warn", f"YouTube title starts with '{head.split()[0]}' and names no character or event in its first 40 chars; 76% of YouTube views came from search, so lead with the name"))
        elif not named:
            f.append(finding("yt_title_search", "warn", "no non-generic tag (character, place or event) appears in the first 40 chars of the YouTube title"))
    if not re.search(r"[?？]", yt.get("pinned_comment") or ""):
        f.append(finding("yt_first_comment", "warn", "youtube.pinned_comment has no question; it is the first comment to post after publishing"))
    return f


def run(cid, langs=None):
    m = json.loads((CONTENT / cid / "manifest.json").read_text())
    langs = langs or m.get("langs") or sorted(p.name for p in (CONTENT / cid).iterdir() if (p / "publish.json").exists())
    if isinstance(langs, str):
        langs = langs.split(",")
    return {lang: check(cid, lang, m.get("episode")) for lang in langs}
