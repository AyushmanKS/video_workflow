---
name: performance-report
description: Produce the owner's performance analytics as a local PDF (Instagram + YouTube, every published episode) with the performance engine `python -m pipeline performance`. Use whenever the owner asks for performance, analytics, stats, "how are we doing", growth, retention, engagement or platform comparison across episodes. Output is always a local PDF opened in Finder, never a published link or terminal-only answer.
---

# Performance report (local PDF)

Owner standing instruction (2026-11-26): "whenever I ask for performance analytics give me such pdf". The reference report is `data/reports/performance-ep01-11-2026-11-26.pdf`. Never publish it as an Artifact or link; the owner wants a local PDF.

## Steps
1. **Refresh and summarise.** `python -m pipeline performance --summary`. This takes read-only snapshots of every publication if the last one is older than 1 h (`--force` to refresh anyway), reads live follower counts, and writes `data/reports/perf-summary-<date>.json` (totals, per-episode table, best/worst, duration buckets, languages, YouTube sources, breakouts, growth, engagement split). Every number in the PDF comes from here or from the database.
2. **Read the summary** and the previous `perf-notes-*.json` (what was recommended last time). Check whether last time's recommendations moved their numbers; say so plainly.
3. **Write the analyst notes** to `data/reports/perf-notes-<date>.json`:
   ```json
   {"verdict": ["2–3 short paragraphs: what is working, what is not, the one surprise"],
    "content_insights": ["patterns: hooks, length, topics, titles, look; each with its number"],
    "growth": ["extra growth bullets (optional)"],
    "recommendations": [{"decision": "…", "evidence": "number from the summary", "confidence": "High|Medium|Needed to learn|Watch"}],
    "assessment": ["overall assessment paragraphs"],
    "plan": {"title": "Plan for Episodes N–M", "rows": [{"area": "…", "plan": "…", "target": "…"}]},
    "data_notes": ["caveats specific to this run"]}
   ```
   `**bold**` is allowed. Every figure must appear in the summary JSON or the database; never invent analytics, trends or audience data. Mark findings on fewer than six comparable posts as directional. Owner decisions (pausing a language, long-form, budget) are written as recommendations for the owner, never as done.
   - **Languages:** if the summary's `drop_candidates` lists a language still in `profiles/languages_active.json` `active`, the owner's standing rule (2026-11-26) applies: recommend dropping it, and once the owner is told, move it to `dropped` with `from_episode` = the next unproduced episode. Recommend how to improve the remaining languages.
4. **Render.** `python -m pipeline performance --no-refresh` renders `data/reports/performance-ep<first>-<last>-<date>.pdf` with the notes and opens it in Finder.
5. **Check the PDF** once: render pages with `swift <scratchpad>/pdfpages.swift <pdf> <dir>` (PDFKit; write the helper from the template below if it is missing) and look at a contact sheet for clipped tables or overlapping labels. Fix and re-render once.
6. **Reply** with the PDF path, a 5–8 line summary of the findings, and what changed since the last report. Keep `data/` out of git (it already is).

## PDFKit page renderer (if missing)
```swift
import AppKit
import PDFKit
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
for i in 0..<doc.pageCount {
    let p = doc.page(at: i)!; let b = p.bounds(for: .mediaBox); let s: CGFloat = 1.3
    let img = NSImage(size: NSSize(width: b.width * s, height: b.height * s)); img.lockFocus()
    NSColor.white.set(); NSRect(origin: .zero, size: img.size).fill()
    let c = NSGraphicsContext.current!.cgContext; c.scaleBy(x: s, y: s); p.draw(with: .mediaBox, to: c); img.unlockFocus()
    try! NSBitmapImageRep(data: img.tiffRepresentation!)!.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(a[2])/p\(i + 1).png"))
}
```

## Cadence
Also run it after every fifth published episode, and before planning a new arc. Long-form videos are reported in section 5; their own chapter retention is out of scope until they have views.

## What the engine cannot see
Impressions and completion rates (neither API reports them for Reels/Shorts), YouTube retention curves for low-view videos, and YouTube Analytics for the last 2–3 days (public counters are used for views). Say so where it matters.
