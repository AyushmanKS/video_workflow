# C0030 G2 review (reviewer, 2026-12-15) — Visual + Audio, en/hi/mr (te pending re-render)

Not listened by ear; contact sheets + qa.md only. No native review for hi/mr/te. tesseract absent (text_artifacts skipped; stray text checked by eye).

**Visual 74/100 (all three).** Chalk style consistent across 10 scenes; sage, king and Shabala recognisable; no stray faces/figures; klein-edited still 02 clean (no "25%"). Visuals follow the beats. Captions legible (widest 866/708/779 px of 1020).

**Audio 80/100 PASS.** speaker_consistency passes (min en 0.674, hi 0.583, mr 0.504). music_under_speech en 11.3 dB, hi 11.2 dB (target ≥12, marginal); mr 12.5 dB pass. mr narration_asr warn-only (scenes 2–7, CER 0.18–0.29; scene 4 highest) — listen.

**Verdicts:** en PASS-with-waivers; hi PASS-with-waivers (duration 58.7 s, 1.3 s under limit); mr PASS-with-waivers (owner listen of scenes 2–7).

**Fixes (all optional, none blocking)**
1. Scene 4 (~15 s): empty thought cloud above the sage may read unfinished.
2. Scene 7 (verse card): a chalk stick over the text in the sampled frame (draw-in prop at sample time).
3. Scenes 8–9: sage-and-cow image while the line names Vishvamitra (as approved at story QA).
4. Scene 9: king tiny beside an oversized cow; acceptable.

**Waivers requested:** safe_zones (scene 6 crown 0.12 vs 0.111), lint_hook (2.5–2.7 s vs 2.2), music_under_speech en/hi, duration_target hi/mr.

**Recommendation:** approve en, hi, mr at G2 with the waivers; no blocking fixes.

## te (reviewer, after the clip 06–07 re-voice)
Verdict WARN, 55.8 s; Visual 67 (safe_zones), Audio 80 PASS, Final 94. speaker_consistency passes (window min 0.479, scene min 0.713). Telugu captions legible (widest 831/1020 px), conjuncts render correctly, verse card matches. No blocking fixes. narration_asr warn-only on scenes 1–2 (CER 0.25): owner listen suggested. Waivers: safe_zones (scene 6), duration_target (55.8 s), narration_asr.
