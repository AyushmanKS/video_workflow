# Status (update at the end of every step)

**Updated:** 2026-12-19.

**Current video:** C0033, "Arjuna vs Karna" (series *Mahabharata Battles*, Ep 1).
- Style: `anime-fight`. Reference: `references/fight.mp4`.
- Format: 9:16, about 52 s, no narration, en/hi/te.
- The owner chose the fighters, the format and the LTX reinstall.

## Checklist
- [x] Reference studied. Results are in `data/refs/fight/study.json`; summary in [01_REFERENCE_STUDY.md](01_REFERENCE_STUDY.md).
- [x] Style profile `profiles/styles/anime-fight.json` written.
- [x] Content folder `content/C0033` created (`pipeline new … --category ai-video --style anime-fight --langs en,hi,te`).
- [x] Storyboard drafted: `content/C0033/storyboard.md` (15 beats, Karna Parva, Day 17).
- [x] Disk freed: old Gradle versions, Xcode DerivedData, and the npm, CocoaPods, SwiftPM and VS Code caches (+39 GB; 77 GB free).
- [ ] **LTX reinstall.** The download was started 2026-12-19 in the old chat: `data/anim_lab/models/ltx-2.3-mlx-q4` (about 20 GB) plus `mlx-community/gemma-3-12b-it-4bit` (about 7.5 GB, HF cache). Verify with [LTX_SETUP.md](LTX_SETUP.md) § Check.
  - 11:34: LTX at 12 of 20 GB. 10:57: LTX at 1.6 of 20 GB (~3 MB/s, still running). The Gemma cache had been deleted by the disk cleanup; its re-download is queued to start when LTX finishes (log `data/anim_lab/logs/dl_gemma.log`, ends with the HF snapshot path). The memory patch is already applied in `data/anim_lab/ltx-2-mlx`.
- [x] **G1 approved in chat on 2026-12-19** ("yes keep both, storyboard approved"). The ending and the Abhimanyu flash are both kept.
  - The gate record is still to come. `pipeline approve <ID> script` only hashes `script.json`, so `pipeline aivideo` must add a storyboard gate (hash `content/<ID>/storyboard.md`). The owner then records it in their terminal before G2.
- [ ] LTX smoke test: one 4 s clip from one keyframe. Time it and review its frames ([LTX_SETUP.md](LTX_SETUP.md)).
- [x] Character sheets and keyframes ([03_PRODUCTION.md](03_PRODUCTION.md) §1–2). Reviewer check.
  - Prompts and the character lock live in `content/C0033/visuals.json` (6 sheets: Arjuna, Karna, Krishna front + 3/4; 23 keys, 12 tier B = the LTX first frames).
  - Generator: `python -m pipeline aikeys C0033 [--which chars|keys] [--only 03,07]` (Z-Image Turbo, heavy lock, cached by prompt hash; changing a prompt or seed regenerates only that image). `pipeline watch` now tracks ai-video keyframes.
  - Done 2026-12-19 (about 43 s per image, 20 min). Reviewer pass 1 found 9 fixes; fixed by re-prompt and new seed (03, 07, 10, 13, 22, 23) and klein edits recorded as `edit` in visuals.json (15, 16, 21; originals in `keys/orig/`). Pass 2: all pass, none block. 13 (cracks, crown) and 16 (wheel grip) are weak and shown to the owner.
  - Sheets: `content/C0033/chars_sheet.jpg`, `content/C0033/keys_sheet.jpg`. **Owner approved them as they are in chat on 2026-12-19 ("approved"), including the weak 13 and 16.**
- [ ] 12 LTX motion clips, run overnight as one background job with `pipeline watch`-style Telegram progress (§3).
- [ ] Tool to build: `pipeline aivideo` (edit, effects, title cards, synth score and SFX, mix, render) (§4–6). **Not written yet.**
- [ ] QA, the reviewer's contact sheet, then G2.
- [ ] Packaging and G3 (slots agreed with the owner), then `/publish` ([04_PUBLISH.md](04_PUBLISH.md)).

## Next action
1. Check that the LTX + Gemma downloads finished ([LTX_SETUP.md](LTX_SETUP.md) § Check); re-run if not (they resume).
2. LTX smoke clip from `keys/03.png`.
3. If the smoke clip passes: the 12 tier-B clips as one overnight background job (§3).
