import json
import subprocess
from pathlib import Path

import cv2
import numpy as np

from . import DATA

INBOX = Path.home() / "Movies" / "Shorts Studio" / "references"
OUT = DATA / "refs"
VIDEO_EXT = (".mp4", ".mov", ".m4v", ".webm", ".mkv")


def frames(path, w=180):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    src = (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
    out = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        h = int(f.shape[0] * w / f.shape[1])
        out.append(cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA))
    cap.release()
    return out, fps, src


def content_box(fs):
    g = np.max(np.stack([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in fs[:: max(1, len(fs) // 40)]]), axis=0)
    rows = np.where(g.max(axis=1) > 24)[0]
    cols = np.where(g.max(axis=0) > 24)[0]
    if not len(rows) or not len(cols):
        return 0, g.shape[0], 0, g.shape[1]
    return int(rows[0]), int(rows[-1]) + 1, int(cols[0]), int(cols[-1]) + 1


def cuts(fs, fps):
    hs = []
    for f in fs:
        hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        h = cv2.calcHist([hsv], [0, 1, 2], None, [16, 8, 8], [0, 180, 0, 256, 0, 256])
        hs.append(cv2.normalize(h, h).flatten())
    d = np.array([0] + [cv2.compareHist(hs[i - 1], hs[i], cv2.HISTCMP_BHATTACHARYYA) for i in range(1, len(hs))])
    med = np.median(d) + 1e-6
    idx = [i for i in range(1, len(d)) if d[i] > max(0.28, 5 * med) and d[i] >= d[max(0, i - 2): i + 3].max()]
    keep = []
    for i in idx:
        if not keep or i - keep[-1] > 2:
            keep.append(i)
    return [round(i / fps, 3) for i in keep]


def motion(fs, a, b):
    zs, txs, tys, rots, mags = [], [], [], [], []
    for i in range(a + 1, b):
        g0 = cv2.cvtColor(fs[i - 1], cv2.COLOR_BGR2GRAY)
        g1 = cv2.cvtColor(fs[i], cv2.COLOR_BGR2GRAY)
        p0 = cv2.goodFeaturesToTrack(g0, 120, 0.01, 6)
        if p0 is None or len(p0) < 8:
            continue
        p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p0, None)
        ok = st.flatten() == 1
        if ok.sum() < 8:
            continue
        m, _ = cv2.estimateAffinePartial2D(p0[ok], p1[ok])
        if m is None:
            continue
        pred = (p0[ok].reshape(-1, 2) @ m[:, :2].T) + m[:, 2]
        mags.append(float(np.median(np.linalg.norm(p1[ok].reshape(-1, 2) - pred, axis=1))))
        zs.append(float(np.hypot(m[0, 0], m[1, 0])))
        txs.append(m[0, 2])
        tys.append(m[1, 2])
        rots.append(np.degrees(np.arctan2(m[1, 0], m[0, 0])))
    if not zs:
        return {"camera": "static"}
    w = fs[0].shape[1]
    zoom = float(np.prod(zs))
    pan = float(np.hypot(np.sum(txs), np.sum(tys))) / w
    subject = float(np.mean(mags))
    cam = "push-in" if zoom > 1.04 else "pull-out" if zoom < 0.96 else "pan" if pan > 0.08 else "static"
    return {"camera": cam, "zoom": round(zoom, 3), "pan_x": round(float(np.sum(txs)) / w, 2), "pan_y": round(float(np.sum(tys)) / w, 2),
            "rot": round(float(np.sum(rots)), 1), "subject_motion": round(subject, 2),
            "kind": "live-motion" if subject > 0.6 else "still-or-camera-only"}


def colour(fs, a, b):
    sub = np.stack(fs[a:b:max(1, (b - a) // 6)]).astype(np.float32) / 255
    hsv = cv2.cvtColor((sub.reshape(-1, sub.shape[2], 3) * 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    lum = 0.114 * sub[..., 0] + 0.587 * sub[..., 1] + 0.299 * sub[..., 2]
    return {"lum": round(float(lum.mean()), 2), "contrast": round(float(lum.std()), 2), "sat": round(float(hsv[..., 1].mean() / 255), 2),
            "warm": round(float((sub[..., 2] - sub[..., 0]).mean()), 3)}


def pcm(path, sr=16000):
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32), sr


def audio(y, sr, cut_times):
    if len(y) < sr:
        return {"has_audio": False}
    hop = 512
    frames_ = len(y) // hop
    spec = np.abs(np.fft.rfft(y[: frames_ * hop].reshape(frames_, hop) * np.hanning(hop), axis=1))
    flux = np.concatenate([[0], np.maximum(np.diff(np.log1p(spec), axis=0), 0).sum(axis=1)])
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fr = sr / hop
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    lo, hi = int(fr * 60 / 180), int(fr * 60 / 60)
    lag = lo + int(np.argmax(ac[lo:hi])) if hi > lo and hi < len(ac) else None
    bpm = round(60 * fr / lag, 1) if lag else None
    peaks = [i / fr for i in range(1, len(flux) - 1) if flux[i] > 2 and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1]]
    pk = np.array(peaks)
    on_hit = sum(1 for c in cut_times if len(pk) and np.min(np.abs(pk - c)) < 0.08)
    rms = np.sqrt(np.mean(y[: frames_ * hop].reshape(frames_, hop) ** 2, axis=1)) + 1e-9
    return {"has_audio": True, "tempo_est": bpm, "cuts_on_transient": f"{on_hit}/{len(cut_times)}",
            "dynamics_db": round(float(20 * np.log10(np.percentile(rms, 95) / np.percentile(rms, 20))), 1)}


def transcript(y):
    try:
        from faster_whisper import WhisperModel
    except Exception:
        return None
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, info = m.transcribe(y, word_timestamps=True, vad_filter=True)
    segs = list(segs)
    words = [w for s in segs for w in (s.words or [])]
    if not words:
        return {"language": info.language, "speech": False}
    spoken = sum(w.end - w.start for w in words)
    return {"language": info.language, "speech": True, "words": len(words), "first_word_at": round(words[0].start, 2),
            "speech_seconds": round(spoken, 1), "wpm": round(60 * len(words) / max(words[-1].end - words[0].start, 1), 0),
            "lines": [{"t": round(s.start, 1), "text": s.text.strip()} for s in segs]}


def sheet(fs, idxs, out, cols=10, label=None):
    tiles = []
    for i in idxs:
        f = fs[min(i, len(fs) - 1)].copy()
        if label:
            cv2.putText(f, label(i), (3, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 255, 255), 1)
        tiles.append(f)
    while len(tiles) % cols:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[r:r + cols]) for r in range(0, len(tiles), cols)]
    img = np.vstack(rows)
    if img.shape[1] > 1568:
        img = cv2.resize(img, (1568, int(img.shape[0] * 1568 / img.shape[1])), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(out), img, [cv2.IMWRITE_JPEG_QUALITY, 80])
    return str(out)


def study(path, speech=True):
    path = Path(path)
    outdir = OUT / path.stem
    outdir.mkdir(parents=True, exist_ok=True)
    fs, fps, src = frames(path)
    if len(fs) < 4:
        raise SystemExit(f"{path.name}: no readable video frames")
    y0, y1, x0, x1 = content_box(fs)
    fs = [f[y0:y1, x0:x1] for f in fs]
    cs = cuts(fs, fps)
    bounds = [0] + [int(round(c * fps)) for c in cs] + [len(fs)]
    shots = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        if b - a < 2:
            continue
        shots.append({"t": round(a / fps, 2), "len": round((b - a) / fps, 2), **motion(fs, a, b), **colour(fs, a, b)})
    y, sr = pcm(path)
    lens = [s["len"] for s in shots]
    mids = [bounds[i] + (bounds[i + 1] - bounds[i]) // 2 for i in range(len(bounds) - 1)]
    overview = sheet(fs, mids, outdir / "shots.jpg", cols=8, label=lambda i: f"{i / fps:.1f}s")
    trans = []
    for c in cs[:24]:
        k = int(round(c * fps))
        trans += list(range(max(0, k - 2), min(len(fs), k + 2)))
    tsheet = sheet(fs, trans, outdir / "cuts.jpg", cols=8, label=lambda i: f"{i / fps:.2f}") if trans else None
    live = sum(1 for s in shots if s.get("kind") == "live-motion")
    res = {"file": path.name, "duration": round(len(fs) / fps, 2), "source_px": list(src),
           "aspect": "9:16" if src[1] > src[0] * 1.5 else "16:9" if src[0] > src[1] * 1.5 else f"{src[0]}x{src[1]}",
           "cuts": len(cs), "avg_shot": round(float(np.mean(lens)), 2) if lens else None, "min_shot": min(lens) if lens else None,
           "max_shot": max(lens) if lens else None, "live_motion_shots": f"{live}/{len(shots)}",
           "cut_times": cs, "shots": shots, "audio": audio(y, sr, cs), "speech": transcript(y) if speech and len(y) > 16000 else None,
           "sheets": [overview, tsheet]}
    (outdir / "study.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    return res


def pending():
    INBOX.mkdir(parents=True, exist_ok=True)
    return sorted(p for p in INBOX.iterdir() if p.suffix.lower() in VIDEO_EXT and not (OUT / p.stem / "study.json").exists())


def summary(r):
    sp = r.get("speech") or {}
    return {"file": r["file"], "dur": r["duration"], "aspect": r["aspect"], "cuts": r["cuts"], "avg_shot": r["avg_shot"],
            "live_motion": r["live_motion_shots"], "tempo": r["audio"].get("tempo_est"), "cuts_on_hits": r["audio"].get("cuts_on_transient"),
            "speech": sp.get("speech"), "lang": sp.get("language"), "wpm": sp.get("wpm"), "first_word": sp.get("first_word_at"),
            "out": str(OUT / Path(r["file"]).stem)}
