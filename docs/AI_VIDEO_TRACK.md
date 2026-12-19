# AI video track (second series, alongside Ramayana)

Started 2026-12-18 at the owner's request. The owner drops reference AI videos. The studio measures how they are cut and made, and turns that into a reusable style, so that new videos in that style come out of the same gated pipeline. The Ramayana Shorts carry on unchanged and keep priority on the heavy-model lock.

## 1. Drop references
Put the files (`.mp4`, `.mov`, `.m4v`, `.webm`) in `shorts-studio/references/`. One folder per style is fine, for example `references/space-facts/`. Pass those files to the command explicitly.

## 2. Measure: `python -m pipeline refstudy [files]`
With no arguments it processes every new file in the inbox. It writes `data/refs/<name>/` with these outputs:

| Output | What it holds |
|---|---|
| `study.json` | Length, aspect, cut times, and per-shot length, camera move (static, push-in, pull-out, pan), subject motion ("live-motion" means real generated video; "still-or-camera-only" means an image with a camera move) and colour (luminance, contrast, saturation, warmth) |
| audio | Tempo estimate, how many cuts land on audio hits, dynamics |
| narration | Language, words per minute, when the first word lands, and the timed transcript (local faster-whisper small) |
| `shots.jpg` | One frame per shot, for the `reviewer` subagent |
| `cuts.jpg` | Frames around each cut, to identify the transitions |

The adapted analyzer comes from reels-studio (`edits/ref_study.py`). It uses no librosa and no network, and the video is read only.

## 3. Style profile (owner approves, with G1)
From the numbers and the reviewer's read of the sheets, Claude writes `profiles/styles/<style>.json`. It holds:
- the rhythm (shot length, cuts per beat);
- the hook (the first frame, and where the first reveal lands);
- the camera-move mix;
- the look (image prompt suffix, grade);
- the caption style (font, position, word-by-word or not);
- the narration pace (WPM, voice);
- the music and SFX character;
- the ending.

The owner sees it next to the first scripts. Nothing is copied from the reference: no clips, audio, characters, logos or text. Only the technique is measured.

## 4. Production (same gates)
1. Script → G1. This uses the storytelling rules and lint, inside the style's duration.
2. Voice. Kokoro (en) or Maya 2 (Indic) are the local, free voices.
3. Images. Z-Image Turbo, with the style's prompt suffix and character tokens.
4. Motion, with two tiers:
   - **Tier A (default):** camera moves, parallax and depth push-ins on stills, timed to the style's rhythm. This is what most "AI story" Shorts use.
   - **Tier B:** a local image-to-video model for shots that need real motion. Wan and LTX were ruled out earlier as too slow on the 16 GB Air. Retest only if the references show live motion in most shots, and adopt only if it renders a 3–5 s clip in reasonable time without breaking the memory rule.
5. Render, then QA, then G2.
6. Packaging, then G3, then `/publish`. This uses the existing queue, Instagram jobs, doctor and no-weekend rule.

## Decisions (owner, 2026-12-18)
- **Channel:** the same YouTube and Instagram accounts as Ramayana.
- **Niche:** the owner gives it per video, along with that video's references.
- **Languages:** en, hi and te. Marathi is Ramayana only.
- **Slots:** agreed per video at G3. They avoid the Ramayana slots, the 17:00–20:00 window when the laptop is closed, and weekends. All published videos share the YouTube daily cap of 6.

**Resume point:** `workflows/ai-video/` (README.md, then STATUS.md).
