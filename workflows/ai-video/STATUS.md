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
- [x] **LTX reinstall.** The download was started 2026-12-19 in the old chat: `data/anim_lab/models/ltx-2.3-mlx-q4` (about 20 GB) plus `mlx-community/gemma-3-12b-it-4bit` (about 7.5 GB, HF cache). Verify with [LTX_SETUP.md](LTX_SETUP.md) § Check.
  - 11:34: LTX at 12 of 20 GB. 10:57: LTX at 1.6 of 20 GB (~3 MB/s, still running). The Gemma cache had been deleted by the disk cleanup; its re-download is queued to start when LTX finishes (log `data/anim_lab/logs/dl_gemma.log`, ends with the HF snapshot path). The memory patch is already applied in `data/anim_lab/ltx-2-mlx`.
- [x] **G1 approved in chat on 2026-12-19** ("yes keep both, storyboard approved"). The ending and the Abhimanyu flash are both kept.
  - The gate record is still to come. `pipeline approve <ID> script` only hashes `script.json`, so `pipeline aivideo` must add a storyboard gate (hash `content/<ID>/storyboard.md`). The owner then records it in their terminal before G2.
- [x] LTX smoke test: one 4 s clip from one keyframe. Time it and review its frames ([LTX_SETUP.md](LTX_SETUP.md)).
- [x] Character sheets and keyframes ([03_PRODUCTION.md](03_PRODUCTION.md) §1–2). Reviewer check.
  - Prompts and the character lock live in `content/C0033/visuals.json` (6 sheets: Arjuna, Karna, Krishna front + 3/4; 23 keys, 12 tier B = the LTX first frames).
  - Generator: `python -m pipeline aikeys C0033 [--which chars|keys] [--only 03,07]` (Z-Image Turbo, heavy lock, cached by prompt hash; changing a prompt or seed regenerates only that image). `pipeline watch` now tracks ai-video keyframes.
  - Done 2026-12-19 (about 43 s per image, 20 min). Reviewer pass 1 found 9 fixes; fixed by re-prompt and new seed (03, 07, 10, 13, 22, 23) and klein edits recorded as `edit` in visuals.json (15, 16, 21; originals in `keys/orig/`). Pass 2: all pass, none block. 13 (cracks, crown) and 16 (wheel grip) are weak and shown to the owner.
  - Sheets: `content/C0033/chars_sheet.jpg`, `content/C0033/keys_sheet.jpg`. **Owner approved them as they are in chat on 2026-12-19 ("approved"), including the weak 13 and 16.**
  - Done 2026-12-19 14:32: `content/C0033/clips/03.mp4`, **5 min wall** (not 12–22), Metal peak 7.99 GB, swap +1.6 GB, the split-encode patch works. Reviewer: usable with trim (0–2.4 s; drift after ~3 s), style holds, the camera push is weak and the draw was already full in the key.
  - Batch rules from it: start keys at the start of an action; motion prompts say "holds/continues", "camera slowly dollies in, background stays fixed, same setting", "flat 2D cel anime, consistent linework"; plan 3 s of usable motion per clip; reroll only clips that drift before 2.4 s (pass: spike ratio < 2.5, first-to-last diff < 40).
  - Downloads: `hf` hung twice on `connector.safetensors` at 3.9 GB; finished with `curl -C -` and a SHA-256 check (see LTX_SETUP).
- [x] 12 LTX motion clips, run overnight as one background job with `pipeline watch`-style Telegram progress (§3).
- [x] Tool built: `pipeline aivideo` (edit, effects, title cards, synth score and SFX, mix, render) (§4–6). Written 2026-12-19: `python -m pipeline aivideo <ID> [--lang en] [--audio-only] [--qa-only]` reads `content/<ID>/edit.json` and renders at about 50 s per language.
- [x] QA, the reviewer's contact sheet. All three PASS; see `content/C0033/review_g2.md`.
  - Clips: 9 took 5.5–8.7 min each. The reviewer trimmed 09, 15 and 21; clip 16 uses two takes.
  - **Key 10 had Krishna firing the bow.** It was regenerated with Arjuna alone (seed 3611) and its clip re-rolled. Lesson: for any shot with both Krishna and Arjuna, check who holds the bow.
- [ ] **G2: the owner watches `content/C0033/{en,hi,te}/C0033-*.mp4`.** The owner pre-authorised the intermediate steps on 2026-12-19 while away; G2, gate recording and publishing stay with the owner.
- [ ] Packaging and G3 (slots agreed with the owner), then `/publish` ([04_PUBLISH.md](04_PUBLISH.md)).

## Next action
1. Owner G2 on the three videos (review note: `content/C0033/review_g2.md`).
2. Add the storyboard / ai-video gate to `pipeline` so the owner can record G1 and G2 for C0033.
3. After G2: packaging (publish.json en/hi/te, AI disclosure) and G3 slots ([04_PUBLISH.md](04_PUBLISH.md)).
