import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

from . import ROOT

CONTENT = ROOT / "content"
MODEL = ROOT / "models" / "z-image-turbo-4bit"
EDIT_MODEL = "mflux-community/flux2-klein-4b-mflux-q8"


def load(cid):
    v = json.loads((CONTENT / cid / "visuals.json").read_text())
    style = json.loads((ROOT / "profiles" / "styles" / f"{v['style']}.json").read_text())
    return v, style["look"]["prompt_suffix"]


def expand(text, chars):
    return re.sub(r"\{([A-Z_]+)\}", lambda m: chars[m.group(1)], text)


def items(cid, which="all"):
    v, suffix = load(cid)
    out = []
    groups = [("sheets", "chars")] if which == "chars" else [("keys", "keys")] if which == "keys" else [("sheets", "chars"), ("keys", "keys")]
    for group, folder in groups:
        for it in v[group]:
            prompt = f"{expand(it['prompt'], v['characters'])}, {suffix}"
            d = CONTENT / cid / folder
            out.append({"id": it["id"], "path": d / f"{it['id']}.png", "base": (d / "orig" / f"{it['id']}.png") if it.get("edit") else d / f"{it['id']}.png",
                        "prompt": prompt, "seed": it["seed"], "size": v["size"], "steps": v["steps"], "edit": it.get("edit"), "edit_seed": it.get("edit_seed", 23)})
    return out


def clip_paths(cid):
    v, _ = load(cid)
    only = v.get("clips_only")
    return [CONTENT / cid / "clips" / f"{k['id']}.mp4" for k in v["keys"] if k.get("tier") == "B" and (not only or k["id"] in only)]


def key_of(it):
    return hashlib.sha256(f"{it['prompt']}|{it['seed']}|{it['size']}|{it['steps']}|{MODEL.name}".encode()).hexdigest()[:20]


def edit_key(it):
    return hashlib.sha256(f"{key_of(it)}|{it['edit']}|{it['edit_seed']}|{EDIT_MODEL}".encode()).hexdigest()[:20]


def exe(name="mflux-generate-z-image-turbo"):
    return str(Path(sys.executable).parent / name)


def fresh(path, k):
    side = path.with_suffix(".hash")
    return path.exists() and side.exists() and side.read_text() == k


def stash(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.replace(path.with_suffix(".prev.png"))


def run(cid, which="all", only=None):
    from .qa import heavy_lock

    todo = [it for it in items(cid, which) if not only or it["id"] in only]
    with heavy_lock(label=f"aikeys {cid}"):
        for n, it in enumerate(todo, 1):
            t0 = time.time()
            k = key_of(it)
            if not fresh(it["base"], k):
                stash(it["base"])
                w, h = it["size"]
                cmd = [exe(), "--model", str(MODEL), "--steps", str(it["steps"]), "--width", str(w), "--height", str(h),
                       "--seed", str(it["seed"]), "--prompt", it["prompt"], "--output", str(it["base"])]
                subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                it["base"].with_suffix(".hash").write_text(k)
            if it["edit"]:
                ek = edit_key(it)
                if not fresh(it["path"], ek):
                    stash(it["path"])
                    cmd = [exe("mflux-generate-flux2-edit"), "--model", EDIT_MODEL, "--base-model", "flux2-klein-4b", "--image-paths", str(it["base"]),
                           "--prompt", it["edit"], "--seed", str(it["edit_seed"]), "--steps", "4", "--output", str(it["path"])]
                    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    it["path"].with_suffix(".hash").write_text(ek)
            if time.time() - t0 > 1:
                print(f"aikeys {cid}: {it['path'].parent.name}/{it['id']} {n}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
