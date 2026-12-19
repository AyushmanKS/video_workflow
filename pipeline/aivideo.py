import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

from . import ROOT

CONTENT = ROOT / "content"
SR = 48000
LOUD = {"I": -14.0, "TP": -1.5, "LRA": 11.0}
COLORS = {"white": (1.0, 1.0, 1.0), "orange": (1.0, 0.55, 0.12), "violet": (0.55, 0.35, 1.0), "gold": (1.0, 0.82, 0.4)}


def ensure_raqm():
    from PIL import features

    lib = "/opt/homebrew/lib"
    if not features.check("raqm") and Path(lib, "libraqm.dylib").exists() and os.environ.get("DYLD_FALLBACK_LIBRARY_PATH") != lib:
        os.environ["DYLD_FALLBACK_LIBRARY_PATH"] = lib
        args = ["-m", "pipeline"] + sys.argv[1:] if sys.argv[0].endswith("__main__.py") else sys.argv
        os.execv(sys.executable, [sys.executable] + args)


def load_edit(cid):
    return json.loads((CONTENT / cid / "edit.json").read_text())


def timeline(edit):
    fps = edit["fps"]
    half = 60.0 / edit["bpm"] / 2
    g0 = edit["grid_start"]
    shots, t = [], 0.0
    target = 0.0
    for i, s in enumerate(edit["shots"]):
        s = dict(s)
        if s.get("type") == "impact":
            dur = s["frames"] / fps
            end = t + dur
            target += dur
        else:
            target += s["dur"]
            nxt = edit["shots"][i + 1] if i + 1 < len(edit["shots"]) else None
            if target <= g0 + 1e-6 or (nxt is not None and nxt.get("type") == "impact"):
                end = target
            else:
                end = g0 + round((target - g0) / half) * half
        f0, f1 = round(t * fps), round(end * fps)
        s["f0"], s["f1"] = f0, max(f1, f0 + 1)
        s["t0"], s["t1"] = s["f0"] / fps, s["f1"] / fps
        shots.append(s)
        t = s["t1"]
    return shots


class Frames:
    def __init__(self, root):
        self.root = root
        self.cache = {}

    def clip(self, rel):
        if rel not in self.cache:
            if len(self.cache) > 3:
                self.cache.pop(next(iter(self.cache)))
            p = self.root / rel
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True)
            w, h = (int(x) for x in r.stdout.strip().split(","))
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
            self.cache[rel] = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
        return self.cache[rel]

    def image(self, rel):
        if rel not in self.cache:
            from PIL import Image

            self.cache[rel] = np.asarray(Image.open(self.root / rel).convert("RGB"))[None]
        return self.cache[rel]

    def get(self, rel, t, fps=24):
        if rel.endswith(".mp4") and not (self.root / rel).exists():
            rel = f"keys/{Path(rel).stem}.png"
        if rel.endswith(".png"):
            return self.image(rel)[0]
        arr = self.clip(rel)
        return arr[min(len(arr) - 1, max(0, int(round(t * fps))))]


def ease(p):
    return p * p * (3 - 2 * p)


def camera(s, t, rng_seed):
    d = max(1e-6, s["t1"] - s["t0"])
    p = min(1.0, max(0.0, t / d))
    z0 = s.get("z", 1.0)
    cx, cy = s.get("cx", 0.5), s.get("cy", 0.5)
    m = s.get("move", "static")
    if m == "push":
        z = z0 * (1 + 0.10 * ease(p))
    elif m == "slowpush":
        z = z0 * (1 + 0.05 * p)
    elif m == "pull":
        z = z0 * (1.12 - 0.12 * ease(p))
    elif m == "punch":
        q = min(1.0, t / 0.18)
        z = z0 * (1.32 - 0.27 * (1 - (1 - q) ** 3) + 0.04 * p)
    elif m == "pan":
        z = z0 * 1.1
        cx = cx - 0.035 + 0.07 * ease(p)
    else:
        z = z0
    amp = s.get("shake", 1.0 if m == "shake" else 0.0)
    if amp:
        z = max(z, 1.06)
        r = np.random.default_rng(rng_seed + int(t * 1000))
        k = amp * 0.018 * math.exp(-t / 0.45) + amp * 0.004
        cx += r.uniform(-k, k)
        cy += r.uniform(-k, k)
    return z, cx, cy


def warp(src, z, cx, cy, W, H):
    import cv2

    h, w = src.shape[:2]
    scale = (w / W) / z
    hw, hh = W * scale / 2, H * scale / 2
    x = min(max(cx * w, hw), w - hw)
    y = min(max(cy * h, hh), h - hh)
    M = np.array([[scale, 0, x - hw], [0, scale, y - hh]], np.float32)
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)


def ink(frame, k):
    import cv2

    g = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    g = cv2.GaussianBlur(g, (5, 5), 0)
    e = cv2.Canny(g, 40, 110)
    e = cv2.dilate(e, np.ones((3, 3), np.uint8), iterations=1)
    lines = e.astype(np.float32) / 255
    if k % 2 == 0:
        out = 1.0 - lines * 0.95
    else:
        out = lines
    return np.repeat(out[..., None], 3, axis=2)


class Particles:
    def __init__(self, W, H, seed):
        r = np.random.default_rng(seed)
        self.W, self.H = W, H
        n = 90
        self.x0 = r.uniform(0, 1, n)
        self.y0 = r.uniform(0, 1, n)
        self.vx = r.uniform(-0.03, 0.03, n)
        self.vy = r.uniform(-0.12, -0.04, n)
        self.size = r.uniform(1.5, 5.0, n)
        self.ph = r.uniform(0, 6.28, n)
        self.wob = r.uniform(0.5, 2.0, n)
        noise = r.normal(size=(24, 14)).astype(np.float32)
        import cv2

        self.haze = cv2.resize(noise, (W // 4 + 200, H // 4), interpolation=cv2.INTER_CUBIC)

    def layer(self, t, color, rise=1.0, focus=None):
        import cv2

        lw, lh = self.W // 2, self.H // 2
        lay = np.zeros((lh, lw, 3), np.float32)
        x = (self.x0 + self.vx * t + 0.01 * np.sin(self.ph + self.wob * t)) % 1.0
        y = (self.y0 + self.vy * t * rise) % 1.0
        if focus is not None:
            fx, fy, fs = focus
            x = fx + (x - 0.5) * fs
        tw = 0.6 + 0.4 * np.sin(self.ph * 3 + t * 6)
        for xi, yi, si, a in zip(x, y, self.size, tw):
            cv2.circle(lay, (int(xi * lw), int(yi * lh)), max(1, int(si / 2)), tuple(float(c * a) for c in color), -1, cv2.LINE_AA)
        glow = cv2.GaussianBlur(lay, (0, 0), 5)
        lay = lay + glow * 1.6
        return cv2.resize(lay, (self.W, self.H), interpolation=cv2.INTER_LINEAR)

    def dust(self, t):
        import cv2

        off = int((t * 30) % 200)
        n = self.haze[:, off:off + self.W // 4]
        n = cv2.resize(n, (self.W, self.H), interpolation=cv2.INTER_LINEAR)
        return np.clip(0.5 + 0.35 * n, 0, 1)[..., None]


def vignette(W, H):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    return np.clip(1 - 0.32 * np.maximum(0, d - 0.55) ** 1.5, 0, 1)[..., None].astype(np.float32)


def title_layer(spec, W, H):
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    eng = ImageFont.Layout.RAQM
    sizes = [190, 90, 190]
    y = int(H * 0.27)
    for line, size in zip(spec["lines"], sizes):
        f = ImageFont.truetype(spec["font"], size, index=spec["index"], layout_engine=eng)
        while dr.textlength(line, font=f) > W * 0.86 and size > 40:
            size -= 8
            f = ImageFont.truetype(spec["font"], size, index=spec["index"], layout_engine=eng)
        b = dr.textbbox((0, 0), line, font=f, stroke_width=10)
        x = (W - (b[2] - b[0])) // 2 - b[0]
        fill = (255, 236, 200, 255) if size < 120 else (255, 196, 70, 255)
        dr.text((x, y - b[1]), line, font=f, fill=fill, stroke_width=10, stroke_fill=(40, 12, 4, 255))
        y += (b[3] - b[1]) + 24
    f = ImageFont.truetype(spec["font"], 46, index=spec["index"], layout_engine=eng)
    b = dr.textbbox((0, 0), spec["sub"], font=f, stroke_width=4)
    dr.text(((W - (b[2] - b[0])) // 2 - b[0], y + 30 - b[1]), spec["sub"], font=f, fill=(255, 240, 220, 255), stroke_width=4, stroke_fill=(30, 10, 4, 255))
    a = np.asarray(img).astype(np.float32) / 255
    return a[..., :3], a[..., 3:4]


def render_frame(n, shots, idx, frames, parts, vig, title, edit, W, H, first_frame):
    fps = edit["fps"]
    s = shots[idx]
    t = n / fps - s["t0"]
    d = s["t1"] - s["t0"]
    p = t / max(d, 1e-6)
    if s.get("type") == "impact":
        k = n - s["f0"]
        src = frames.get(s["src"], s["at"], fps)
        base = warp(src, 1.08 + 0.02 * k, 0.5, 0.5, W, H)
        out = ink(base, k)
        if s.get("frames", 3) > 3 and k >= 3:
            out = np.clip(out * 0.4 + 0.6, 0, 1)
        return out
    src_t = s.get("in", 0.0) + t * s.get("speed", 1.0)
    src = frames.get(s["src"], src_t, fps)
    z, cx, cy = camera(s, t, edit["seed"] * 97 + idx)
    img = warp(src, z, cx, cy, W, H).astype(np.float32) / 255
    fx = s.get("fx", [])
    if "dust" in fx:
        hz = parts.dust(n / fps)
        img = img * (1 - 0.10 * hz) + np.array([0.85, 0.66, 0.45], np.float32) * 0.10 * hz
    if "ghost" in fx:
        g = img.mean(axis=2, keepdims=True)
        img = np.clip(0.18 + 0.6 * (g * np.array([0.6, 0.8, 1.15], np.float32)), 0, 1)
        img = img * (0.75 + 0.25 * math.sin(n * 1.7) ** 2)
        img = img * min(1.0, t / 0.12) * min(1.0, (d - t) / 0.12 + 0.2)
    if "violet_glow" in fx:
        img = img + np.array(COLORS["violet"], np.float32) * 0.06 * (0.6 + 0.4 * math.sin(t * 9))
    if "violet_fade" in fx:
        img = img + np.array(COLORS["violet"], np.float32) * 0.18 * max(0.0, 1 - p) * (0.7 + 0.3 * math.sin(t * 14))
    if "gold_glow" in fx:
        img = img + np.array(COLORS["gold"], np.float32) * 0.08 * (0.5 + 0.5 * p)
    if "embers" in fx:
        img = img + parts.layer(n / fps, COLORS["orange"]) * 0.9
    if "gold_rise" in fx:
        img = img + parts.layer(n / fps * 1.6, COLORS["gold"], rise=1.8, focus=(0.5, 0.0, 0.45)) * 0.9 * min(1.0, t / 0.6)
        img = img + np.array(COLORS["gold"], np.float32) * 0.06 * ease(p)
    if "fireflash" in fx:
        a = 0.9 * math.exp(-t / 0.12)
        img = img + (np.array(COLORS["orange"], np.float32) - img) * a
    if "flash_violet" in fx:
        a = 0.85 * math.exp(-t / 0.08)
        img = img + (np.array(COLORS["violet"], np.float32) - img) * a
    if "flash_end" in fx and d - t < 0.2:
        a = 1 - (d - t) / 0.2
        img = img + (1 - img) * a * 0.95
    if "whiteout" in fx:
        a = min(1.0, 0.35 + p * 1.1)
        img = img + (1 - img) * a
    if "fade_from_white" in fx and t < 0.5:
        img = img + (1 - img) * (1 - t / 0.5)
    if "wipe" in fx and d - t < 0.3:
        q = 1 - (d - t) / 0.3
        xx = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
        c = -0.4 + 1.8 * q
        band = np.clip(1 - np.abs(xx - c) / 0.35, 0, 1) ** 0.7
        img = img * (1 - 0.92 * band) + np.array([0.42, 0.3, 0.2], np.float32) * 0.92 * band
    if "loop_to_first" in fx and d - t < 0.35:
        a = 1 - (d - t) / 0.35
        img = img * (1 - a) + first_frame * a
    img = img * vig
    if title is not None and s.get("title"):
        rgb, al = title
        q = min(1.0, t / 0.25)
        fade = min(1.0, (d - t) / 0.15)
        img = img * (1 - al * q * fade) + rgb * al * q * fade
    return np.clip(img, 0, 1)


def render_video(cid, lang, wav, out, log=print):
    import cv2

    ensure_raqm()
    edit = load_edit(cid)
    W, H = edit["size"]
    fps = edit["fps"]
    shots = timeline(edit)
    total = shots[-1]["f1"]
    frames = Frames(CONTENT / cid)
    parts = Particles(W, H, edit["seed"])
    vig = vignette(W, H)
    title = title_layer(edit["titles"][lang], W, H) if lang in edit["titles"] else None
    first = warp(frames.get(edit["shots"][0]["src"], 0), 1.0, 0.5, 0.5, W, H).astype(np.float32) / 255 * vig
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".part.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "h264_videotoolbox", "-b:v", "14M", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(tmp)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    idx = 0
    t0 = time.time()
    for n in range(total):
        while n >= shots[idx]["f1"]:
            idx += 1
        img = render_frame(n, shots, idx, frames, parts, vig, title, edit, W, H, first)
        proc.stdin.write((img * 255 + 0.5).astype(np.uint8).tobytes())
        if n % 240 == 0:
            log(f"aivideo {cid} {lang}: frame {n}/{total} {time.time() - t0:.0f}s")
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit(f"ffmpeg failed for {out}")
    tmp.replace(out)
    return total / fps


def bandnoise(n, lo, hi, rng):
    x = rng.normal(size=n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n)
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def env(n, a, r):
    t = np.arange(n) / SR
    return (np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))).astype(np.float32)


def sweep_noise(n, f_lo, f_hi, rng, up=True):
    seg = max(1, n // 24)
    out = np.zeros(n, np.float32)
    for i in range(0, n, seg):
        q = i / max(1, n - 1)
        c = f_lo * (f_hi / f_lo) ** (q if up else 1 - q)
        m = min(seg, n - i)
        b = bandnoise(m + 64, c * 0.7, c * 1.4, rng)[:m]
        w = np.hanning(m) if m > 8 else np.ones(m)
        out[i:i + m] += b * w
    return out


def taiko(rng, big=False):
    n = int((1.2 if big else 0.6) * SR)
    t = np.arange(n) / SR
    f = (58 if big else 72) * (1 + 1.6 * np.exp(-t / 0.025))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.45 if big else 0.22))
    skin = bandnoise(n, 120, 2500, rng) * np.exp(-t / 0.03) * 0.5
    return ((body + skin) * (1.0 if big else 0.8)).astype(np.float32)


def dhol(rng, high=False):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    if high:
        return (bandnoise(n, 1800, 7000, rng) * np.exp(-t / 0.035) * 0.45 + np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.05) * 0.25).astype(np.float32)
    f = 95 * (1 + 0.8 * np.exp(-t / 0.02))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) * 0.7 + bandnoise(n, 200, 1500, rng) * np.exp(-t / 0.02) * 0.2).astype(np.float32)


def saw(f, n, rng, harmonics=18):
    t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for k in range(1, harmonics + 1):
        out += (np.sin(2 * np.pi * k * f * (1 + rng.normal(0, 0.0015)) * t + rng.uniform(0, 6.28)) / k).astype(np.float32)
    return out


def brass(rng, freqs, dur, attack=0.02, release=0.35):
    n = int(dur * SR)
    out = sum(saw(f, n, rng, 14) for f in freqs) / len(freqs)
    t = np.arange(n) / SR
    e = np.minimum(1, t / attack) * np.exp(-np.maximum(0, t - attack) / release)
    return (out * e).astype(np.float32)


def tanpura(f, dur, rng):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    c = 3 + 11 * (1 - np.exp(-t / 1.4))
    for k in range(1, 22):
        amp = k ** -0.75 * np.exp(-t / (3.8 / (1 + 0.07 * k)))
        boost = 1 + 1.5 * np.exp(-((k - c) ** 2) / 5)
        out += amp * boost * np.sin(2 * np.pi * k * f * t + rng.uniform(0, 6.28))
    return (out * np.minimum(1, t / 0.008)).astype(np.float32)


def sfx(kind, dur, rng):
    n = max(1, int(dur * SR))
    t = np.arange(n) / SR
    if kind == "boom":
        f = 52 * (1 + 1.2 * np.exp(-t / 0.05))
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (dur * 0.45))
        crack = bandnoise(n, 80, 5000, rng) * np.exp(-t / 0.08) * 0.8
        return (sub * 1.1 + crack).astype(np.float32)
    if kind in ("whoosh", "whoosh_soft"):
        w = sweep_noise(n, 400, 3500, rng) * np.sin(np.pi * t / dur) ** 2
        return (w * (0.5 if kind == "whoosh_soft" else 1.0)).astype(np.float32)
    if kind == "riser":
        w = sweep_noise(n, 250, 6000, rng) * (t / dur) ** 2
        tone = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (2 * t / dur)) / SR) * (t / dur) ** 2 * 0.3
        return (w * 0.8 + tone).astype(np.float32)
    if kind == "fire":
        roar = bandnoise(n, 60, 900, rng) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3.1 * t)))
        crack = np.zeros(n, np.float32)
        for c in rng.integers(0, max(1, n - 800), int(dur * 25)):
            crack[c:c + 800] += bandnoise(800, 1500, 8000, rng) * np.exp(-np.arange(800) / 90) * rng.uniform(0.2, 0.6)
        e = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.3 + 0.05)
        return ((roar * 0.8 + crack) * e).astype(np.float32)
    if kind == "steam":
        h = bandnoise(n, 2500, 11000, rng) * np.minimum(1, t / 0.05) * np.exp(-t / (dur * 0.6))
        return (h * 0.7).astype(np.float32)
    if kind in ("hum", "hum_fade"):
        x = saw(98, n, rng, 10) * 0.5 + saw(147.5, n, rng, 8) * 0.35
        trem = 0.7 + 0.3 * np.sin(2 * np.pi * 7 * t)
        e = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.2 + 0.02)
        if kind == "hum_fade":
            e = e * np.exp(-t / (dur * 0.4))
        return (x * trem * e * 0.5).astype(np.float32)
    if kind == "debris":
        out = np.zeros(n, np.float32)
        for c in rng.integers(0, max(1, n - 1500), int(dur * 30)):
            out[c:c + 1500] += bandnoise(1500, 300, 6000, rng) * np.exp(-np.arange(1500) / 200) * rng.uniform(0.2, 0.7)
        return out * np.exp(-t / max(dur * 0.6, 0.1)).astype(np.float32)
    if kind == "wind":
        w = bandnoise(n, 150, 1400, rng) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t + 1.0))
        e = np.minimum(1, t / 0.3) * np.minimum(1, (dur - t) / 0.3 + 0.02)
        return (w * e * 0.5).astype(np.float32)
    if kind == "creak":
        f = 180 + 60 * np.sin(2 * np.pi * 2.5 * t)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * bandnoise(n, 300, 3000, rng) * 0.4
        return (x * np.sin(np.pi * t / dur)).astype(np.float32)
    return np.zeros(n, np.float32)


def add(buf, x, t, gain):
    i = int(t * SR)
    if i >= len(buf) or i + len(x) <= 0:
        return
    j = min(len(buf), i + len(x))
    buf[max(0, i):j] += x[max(0, -i):j - i] * gain


def soundtrack(cid):
    edit = load_edit(cid)
    shots = timeline(edit)
    total = shots[-1]["t1"]
    rng = np.random.default_rng(edit["seed"])
    n = int((total + 0.5) * SR)
    drums, music, fxb = np.zeros(n, np.float32), np.zeros(n, np.float32), np.zeros(n, np.float32)
    beat = 60.0 / edit["bpm"]
    g0 = edit["grid_start"]
    sa = 146.83
    brk = next(s["t0"] for s in shots if s.get("section") == "break")
    final = next(s["t0"] for s in shots if s.get("hit") == "final")
    ending = next(s["t0"] for s in shots if s.get("section") == "ending")
    tp = 0.0
    seq = [sa * 0.75, sa, sa, sa * 0.5]
    k = 0
    while tp < total:
        add(music, tanpura(seq[k % 4], 3.2, rng), tp, 0.16)
        tp += 0.9
        k += 1
    b = 0
    while g0 + b * beat < total:
        t = g0 + b * beat
        pos = b % 4
        if t < 6.0:
            if pos == 0:
                add(drums, taiko(rng), t, 0.7)
        elif t < brk:
            hot = t >= 17.0
            climax = t >= 28.0
            if pos in (0, 2) or climax:
                add(drums, taiko(rng), t, 0.75 if climax else 0.65)
            add(drums, dhol(rng), t + beat / 2, 0.45)
            add(drums, dhol(rng, True), t, 0.35)
            add(drums, dhol(rng, True), t + beat / 2, 0.25)
            if hot:
                add(drums, dhol(rng, True), t + beat / 4, 0.18)
                add(drums, dhol(rng, True), t + 3 * beat / 4, 0.18)
            if climax and pos == 0:
                add(music, brass(rng, [sa / 2, sa * 0.6, sa * 0.75], beat * 1.6), t, 0.32)
        elif t < brk + 4 * beat * 2:
            if pos == 0:
                add(drums, taiko(rng), t, 0.35)
        elif t < final:
            q = (t - brk) / max(1e-3, final - brk)
            add(drums, dhol(rng, True), t, 0.2 + 0.3 * q)
            add(drums, dhol(rng, True), t + beat / 2, 0.2 + 0.3 * q)
            if t > final - 2 * beat:
                add(drums, dhol(rng, True), t + beat / 4, 0.4)
                add(drums, dhol(rng, True), t + 3 * beat / 4, 0.4)
            if pos == 0:
                add(drums, taiko(rng), t, 0.55)
        b += 1
    add(music, brass(rng, [sa / 2, sa * 0.6, sa * 0.75], final - brk + 0.5, attack=1.2, release=6.0), brk, 0.16)
    add(music, brass(rng, [sa / 2, sa * 0.75, sa], total - ending + 0.4, attack=1.0, release=4.0), ending, 0.22)
    for s in shots:
        h = s.get("hit")
        if h == "big":
            add(drums, taiko(rng, True), s["t0"], 0.9)
            add(music, brass(rng, [sa / 2, sa * 0.6, sa * 0.75], 0.7), s["t0"], 0.38)
        elif h == "small":
            add(drums, taiko(rng), s["t0"], 0.55)
        elif h == "final":
            add(drums, taiko(rng, True), s["t0"], 1.1)
            add(music, brass(rng, [sa / 4, sa / 2, sa * 0.75, sa], 2.5, release=1.4), s["t0"], 0.5)
        for kind, off, dur in s.get("sfx", []):
            gain = {"boom": 0.75, "riser": 0.45, "whoosh": 0.5, "whoosh_soft": 0.4, "fire": 0.42, "steam": 0.35, "hum": 0.35, "hum_fade": 0.35, "debris": 0.4, "wind": 0.35, "creak": 0.3}.get(kind, 0.4)
            add(fxb, sfx(kind, dur, rng), s["t0"] + off, gain)
    mix = drums * 0.9 + music + fxb
    fade = np.ones(n, np.float32)
    fl = int(0.4 * SR)
    end = int(total * SR)
    fade[end - fl:end] = np.linspace(1, 0.35, fl)
    fade[end:] = 0
    mix = mix * fade
    mix = mix[:end]
    stereo = np.stack([mix, mix], axis=1)
    return stereo / (np.abs(stereo).max() + 1e-9) * 0.7


def loudnorm(raw, out):
    af = f"loudnorm=I={LOUD['I']}:TP={LOUD['TP']}:LRA={LOUD['LRA']}:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(raw), "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    af2 = (f"loudnorm=I={LOUD['I']}:TP={LOUD['TP']}:LRA={LOUD['LRA']}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
           f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", af2, "-ar", str(SR), str(out)], check=True)


def build_audio(cid):
    from scipy.io import wavfile

    d = CONTENT / cid / "audio"
    d.mkdir(exist_ok=True)
    raw, out = d / "mix_raw.wav", d / "mix.wav"
    wavfile.write(raw, SR, soundtrack(cid).astype(np.float32))
    loudnorm(raw, out)
    return out


def measure(path):
    af = f"loudnorm=I={LOUD['I']}:TP={LOUD['TP']}:LRA={LOUD['LRA']}:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    return float(m["input_i"]), float(m["input_tp"])


def qa(cid, lang):
    p = CONTENT / cid / lang / f"{cid}-{lang}.mp4"
    edit = load_edit(cid)
    W, H = edit["size"]
    checks = []

    def chk(name, ok, detail):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    if not p.exists():
        chk("exists", False, str(p))
        return checks
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,sample_rate,channels", "-show_entries", "format=duration", "-of", "json", str(p)], capture_output=True, text=True, check=True)
    info = json.loads(r.stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    lo, hi = load_style(edit)
    missing = sorted({s["src"] for s in edit["shots"] if not (CONTENT / cid / s["src"]).exists()})
    chk("sources_present", not missing, f"missing {missing}" if missing else "all clips and keys present")
    chk("resolution", (v["width"], v["height"]) == (W, H), f"{v['width']}x{v['height']}")
    chk("fps", v["r_frame_rate"] == f"{edit['fps']}/1", v["r_frame_rate"])
    chk("duration_target", lo <= dur <= hi, f"{dur:.2f} s (target {lo}-{hi})")
    chk("duration_hard_limit", dur < 60, f"{dur:.2f} s")
    chk("audio_stream", a is not None and int(a.get("channels", 0)) == 2, json.dumps(a and {"sr": a.get("sample_rate"), "ch": a.get("channels")}))
    i, tp = measure(p)
    chk("loudness", abs(i - LOUD["I"]) <= 1.0, f"{i:.1f} LUFS")
    chk("true_peak", tp <= -1.0, f"{tp:.1f} dBTP")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vf", "blackdetect=d=0.3:pix_th=0.08", "-an", "-f", "null", "-"], capture_output=True, text=True)
    blacks = [l for l in r.stderr.splitlines() if "black_start" in l]
    chk("black_frames", not blacks, f"{len(blacks)} segments")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-vf", "freezedetect=n=0.0008:d=1.0", "-an", "-f", "null", "-"], capture_output=True, text=True)
    frz = [l.split("freeze_start:")[1].strip() for l in r.stderr.splitlines() if "freeze_start" in l]
    chk("frozen_video", not frz, f"freezes at {frz}" if frz else "none")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "silencedetect=n=-45dB:d=1.0", "-vn", "-f", "null", "-"], capture_output=True, text=True)
    sil = [l for l in r.stderr.splitlines() if "silence_start" in l]
    chk("audio_silence", not sil, f"{len(sil)} gaps")
    return checks


def load_style(edit):
    m = json.loads((CONTENT / edit["id"] / "manifest.json").read_text())
    st = json.loads((ROOT / "profiles" / "styles" / f"{m['style']}.json").read_text())
    lo, hi = st["format"]["target_s"]
    return lo, hi


def sheet(cid, lang):
    p = CONTENT / cid / lang / f"{cid}-{lang}.mp4"
    d = CONTENT / cid / lang / "frames"
    d.mkdir(exist_ok=True)
    edit = load_edit(cid)
    shots = timeline(edit)
    outs = []
    for i, s in enumerate(shots):
        t = (s["t0"] + s["t1"]) / 2
        f = d / f"s{i:02d}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(p), "-frames:v", "1", "-vf", "scale=270:-1", str(f)], check=True)
        outs.append(f)
    return outs


def run(cid, langs, audio_only=False, qa_only=False):
    m = json.loads((CONTENT / cid / "manifest.json").read_text())
    langs = langs or m["languages"]
    results = {}
    if not qa_only:
        ensure_raqm()
        wav = build_audio(cid)
        i, tp = measure(wav)
        print(f"aivideo {cid}: score + sfx {wav.relative_to(ROOT)} {i:.1f} LUFS {tp:.1f} dBTP", flush=True)
        if audio_only:
            return
        for lang in langs:
            out = CONTENT / cid / lang / f"{cid}-{lang}.mp4"
            t0 = time.time()
            dur = render_video(cid, lang, wav, out)
            print(f"aivideo {cid} {lang}: {out.relative_to(ROOT)} {dur:.2f} s in {time.time() - t0:.0f} s", flush=True)
    for lang in langs:
        checks = qa(cid, lang)
        results[lang] = checks
        bad = [c for c in checks if not c["ok"]]
        print(f"aivideo qa {cid} {lang}: {'PASS' if not bad else 'FAIL'} " + "; ".join(f"{c['check']}={c['detail']}" for c in (bad or checks[:4])), flush=True)
    (CONTENT / cid / "qa_aivideo.json").write_text(json.dumps({"checked_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "results": results}, indent=2, ensure_ascii=False))
    return results
