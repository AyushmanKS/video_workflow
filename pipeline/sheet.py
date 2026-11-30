import json
import math
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from . import CONTENT

LONG_EDGE = 1568


def font(size=18):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", size)
    except OSError:
        return ImageFont.load_default()


def tile(paths, out, cols=None, labels=None, long_edge=LONG_EDGE):
    ims = [Image.open(p).convert("RGB") for p in paths]
    if not ims:
        raise SystemExit("sheet: no images")
    n = len(ims)
    cols = cols or min(6, math.ceil(math.sqrt(n * 1.6)))
    rows = math.ceil(n / cols)
    w, h = ims[0].size
    cell_w = max(80, (long_edge - 4 * (cols + 1)) // cols)
    cell_h = int(cell_w * h / w)
    sheet_h = rows * (cell_h + 4) + 4
    if sheet_h > long_edge:
        cell_h = (long_edge - 4 * (rows + 1)) // rows
        cell_w = int(cell_h * w / h)
    canvas = Image.new("RGB", (cols * (cell_w + 4) + 4, rows * (cell_h + 4) + 4), (40, 40, 40))
    d = ImageDraw.Draw(canvas)
    f = font(max(12, cell_w // 12))
    for k, im in enumerate(ims):
        x, y = 4 + (k % cols) * (cell_w + 4), 4 + (k // cols) * (cell_h + 4)
        canvas.paste(im.resize((cell_w, cell_h), Image.LANCZOS), (x, y))
        lab = (labels[k] if labels else str(k + 1))
        d.rectangle([x, y, x + d.textlength(lab, font=f) + 8, y + f.size + 6], fill=(0, 0, 0))
        d.text((x + 4, y + 2), lab, font=f, fill=(255, 220, 0))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, quality=85)
    return out, canvas.size


def video_frames(video, times, dst):
    paths = []
    for i, t in enumerate(times):
        p = Path(dst) / f"f{i:02d}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=360:-2", str(p)], check=True)
        paths.append(p)
    return paths


def duration(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def scene_times(work):
    tl = work / "timeline.json"
    if not tl.exists():
        return None
    scenes = json.loads(tl.read_text()).get("scenes", [])
    return [(s["start"] + s["end"]) / 2 for s in scenes if "start" in s and "end" in s] or None


def contact(cid, lang, n=12, out=None):
    work = CONTENT / cid / lang
    video = next((p for p in (work / f"{cid}-{lang}.mp4", *sorted(work.glob("*.mp4"))) if p.exists()), None)
    if not video:
        raise SystemExit(f"contact: no video in {work}")
    times = scene_times(work)
    if not times:
        dur = duration(video)
        times = [dur * (i + 0.5) / n for i in range(n)]
    out = Path(out) if out else work / "qa_contact.jpg"
    with tempfile.TemporaryDirectory() as tmp:
        paths = video_frames(video, times, tmp)
        labels = [f"{i + 1} · {t:.1f}s" for i, t in enumerate(times)]
        return tile(paths, out, labels=labels)
