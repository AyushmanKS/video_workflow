# C0025 G2 review (reviewer, 2026-12-08)

Scores: Visual 74 for all four languages (automatic Visual 67 NOT PASSED, from safe_zones only). Audio en 80, hi 80, te 66, mr 66 (automatic: en/hi 80 PASS, te/mr 60 NOT PASSED). Automatic QA verdict: WARN in all four. Final: en 100, hi 94, te 100, mr 100 (QA reports #297 en, #298 hi, #299 te, #301 mr).

speaker_consistency passes in all four (window_min en 0.655, hi 0.594, te 0.62, mr 0.581). The mr scene 9 narration was regenerated after a pitch-drift fail and now passes.

te and mr are unreviewed languages: CER is warn-only and there is no native-level judgement. Audio notes come from tool metrics only; the reviewer did not listen.

**Nothing blocks G2.** Every reject-class check passes.

Visual: the scenes follow the narration in all four languages. The chalk style is consistent, the Ahalya and Rama faces match, there are no stray figures, extra faces or text artifacts, and the verse card is legible. text_artifacts was skipped because tesseract is missing, so on-screen text was checked by eye.

## Warnings and recommendations
1. safe_zones (all four): artwork crosses the title zone in scenes 2, 6, 7 and 11 and the caption zone in scene 5. Waive: the cause is the artwork, as on C0023 and C0024.
2. lint_hook (all four): the hook is spoken in 2.3–2.8 s against the 2.2 s lint threshold. Waive: it is still under the 3.0 s hook rule.
3. duration_target (hi only): 55.83 s, 0.83 s over the 55 s target and under the 60 s limit. Waive.
4. music_under_speech: en, hi and mr are at 10.3–11.8 dB, below the 12 dB target. Optional: lower the music by 1.5–2 dB, or waive.
5. speech_rate (te scene 4): 35 % faster than the te reference. Check by ear.
6. narration_asr (warn-only): te scene 11 CER 0.154; mr scene 7 CER 0.25 and scene 10 CER 0.156. Check by ear, mr scene 7 first.
7. character_similarity and text_artifacts were skipped because a tool or model is missing.

## Known decisions
- Still 00 shows Rama alone: accept. The narration names only Rama, and Lakshmana appears in scenes 4 and 5.
- Klein edits 00, 01, 08 and 10: accept.
- Still 09 is the original: accept.
- The verse card is static: accept.

## Optional fixes
1. Record waivers for safe_zones and lint_hook in all four languages, and for duration_target in hi.
2. Lower the music bed 1.5–2 dB on en, hi and mr.
3. Owner by-ear check: te scenes 4 and 11, mr scenes 7 and 10, and the verse reading in te and mr.
4. Tight but legible title text: on the closing scene in te and mr, and on te scene 8.
5. The chalk-pen icon appears mid draw-in on the verse card. This is normal.
