from PIL import Image

from pipeline import brief, sheet, watch

DOC = """## 22. Current status
- **Newest block:**
  - line a
  - line b
- **Older block:**
  - old
## 23. Exact next steps
**Immediate:** do X.
0. Standing decisions
"""


def test_brief_sections():
    assert brief.latest_status(brief.section(DOC, 22)) == ["- **Newest block:**", "  - line a", "  - line b"]
    assert brief.immediate(brief.section(DOC, 23)) == ["**Immediate:** do X."]


def test_sheet_tiles_and_caps_size(tmp_path):
    paths = []
    for i in range(12):
        p = tmp_path / f"{i}.png"
        Image.new("RGB", (1080, 1920), (i * 20, 0, 0)).save(p)
        paths.append(p)
    out, size = sheet.tile(paths, tmp_path / "s.jpg")
    assert max(size) <= sheet.LONG_EDGE and (tmp_path / "s.jpg").exists()


def test_watch_reports_finish_without_polling(monkeypatch):
    sent = []
    monkeypatch.setattr(watch, "send", lambda t, x: sent.append(t))
    monkeypatch.setattr(watch.time, "sleep", lambda s: None)
    snaps = iter([{"steps": [{"status": "running"}]}, {"steps": [{"status": "done"}]}])
    import pipeline.progress as progress

    monkeypatch.setattr(progress, "snapshot", lambda cid: next(snaps))
    monkeypatch.setattr(progress, "oneline", lambda s: "line")
    monkeypatch.setattr(watch, "busy", lambda cid: True)
    watch.run("C9999", every=0)
    assert sent[0].endswith("progress") and sent[-1] == "C9999 finished"
