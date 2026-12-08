# C0024 G2 review (reviewer, 2026-12-08)

Scores: en 84, hi 82, te 80, mr 80. Automatic QA: all WARN, Final 94/100 (#293 en, #294 hi, #295 te, #296 mr). Visual 67 NOT PASSED (safe_zones only); Audio 80 PASS; speaker_consistency pass in all four (window_min en 0.676, hi 0.573, te 0.636, mr 0.534).

Scene order and visuals match the narration in every language; chalk style consistent; no stray figures or faces; verse card 1.48.30 legible; no subtitle/language mismatches.

Fixes
1. Process: safe_zones needs a waiver. Detail: scene 7 title-zone stroke energy 0.12 and scene 10 0.22 (> p90 0.111). Cause is artwork (the gate arch in scene 7, the intended far glow in scene 10), not captions; same flag waived on C0023.
2. Optional, closing scene hi/te/mr: the question title sits close to the right edge ("?" nearly touches in hi/mr).
3. Optional, hi scenes 6-7: chalk-pen icon caught mid draw-in on the sheet; normal draw-in.
4. Optional, audio: en 11.5 dB / hi 11.8 dB music_under_speech (warn); p10 3.2/3.9 dB. Lowering the bed 1-2 dB is cheap.
5. Optional, te/mr: unreviewed-language; narration_asr warn-only; owner's by-ear check of the verse stays the gate.
6. Durations en 55.33, hi 56.07, te 56.70, mr 55.90 s: duration_target warn, under the 60 s hard limit.

Rig: head nods tried twice (hand-placed and mask-fitted) and dropped for torn strokes; motion is camera pushes plus glows on scenes 02/04/06/07/09; rig-qa pass, no waivers.
