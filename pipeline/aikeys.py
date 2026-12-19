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
            out.append({"id": it["id"], "path": CONTENT / cid / folder / f"{it['id']}.png", "prompt": prompt, "seed": it["seed"], "size": v["size"], "steps": v["steps"]})
    return out


def key_of(it):
    return hashlib.sha256(f"{it['prompt']}|{it['seed']}|{it['size']}|{it['steps']}|{MODEL.name}".encode()).hexdigest()[:20]


def exe():
    return str(Path(sys.executable).parent / "mflux-generate-z-image-turbo")


def run(cid, which="all", only=None):
    from .qa import heavy_lock

    todo = [it for it in items(cid, which) if not only or it["id"] in only]
    with heavy_lock(label=f"aikeys {cid}"):
        for n, it in enumerate(todo, 1):
            side = it["path"].with_suffix(".hash")
            k = key_of(it)
            if it["path"].exists() and side.exists() and side.read_text() == k:
                continue
            it["path"].parent.mkdir(parents=True, exist_ok=True)
            if it["path"].exists():
                it["path"].replace(it["path"].with_suffix(".prev.png"))
            t0 = time.time()
            w, h = it["size"]
            cmd = [exe(), "--model", str(MODEL), "--steps", str(it["steps"]), "--width", str(w), "--height", str(h),
                   "--seed", str(it["seed"]), "--prompt", it["prompt"], "--output", str(it["path"])]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            side.write_text(k)
            print(f"aikeys {cid}: {it['path'].parent.name}/{it['id']} {n}/{len(todo)} {time.time() - t0:.0f}s", flush=True)
