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
- [ ] **LTX reinstall.** The download was started 2026-12-19 in the old chat: `data/anim_lab/models/ltx-2.3-mlx-q4` (about 20 GB) plus `mlx-community/gemma-3-12b-it-4bit` (about 7.5 GB, HF cache). Verify with [LTX_SETUP.md](LTX_SETUP.md) § Check. The memory patch is already applied in `data/anim_lab/ltx-2-mlx`.
- [ ] **G1: the owner approves the storyboard in chat.** Show them the beat table. Two open questions:
  1. The ending: Karna's light enters the sun, then the video loops to sunrise.
  2. The Abhimanyu memory flash in beat 12.
- [ ] LTX smoke test: one 4 s clip from one keyframe. Time it and review its frames ([LTX_SETUP.md](LTX_SETUP.md)).
- [ ] Character sheets and keyframes, about 22 images ([03_PRODUCTION.md](03_PRODUCTION.md) §1–2). Reviewer check.
- [ ] 12 LTX motion clips, run overnight as one background job with `pipeline watch`-style Telegram progress (§3).
- [ ] Tool to build: `pipeline aivideo` (edit, effects, title cards, synth score and SFX, mix, render) (§4–6). **Not written yet.**
- [ ] QA, the reviewer's contact sheet, then G2.
- [ ] Packaging and G3 (slots agreed with the owner), then `/publish` ([04_PUBLISH.md](04_PUBLISH.md)).

## Next action
Check that the LTX download finished. Then ask the owner for the G1 storyboard approval, if they haven't given it in chat already.
