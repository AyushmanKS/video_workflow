# C0026 G2 review (reviewer, 2026-12-08)

Scope: en contact sheet viewed; hi/te/mr share stills and rig. Audio from tool metrics only.

## Verdicts
- en (#302) WARN 54.1 s: Story 91, Visual 33 (chalk_density, safe_zones; reviewer 72), Audio 80, Final 100.
- hi (#306) WARN 54.23 s: Story 91, Visual 33 (reviewer 72), Audio 80, Final 100. Scene-1 voice regenerated after a speaker_consistency fail (#303); now passes.
- te (#304) WARN 56.8 s: Story 91, Visual 33, Audio 60 (narration_asr, speech_rate; reviewer 66), Final 94. Unreviewed language.
- mr (#305) WARN 55.27 s: Story 82, Visual 33, Audio 80, Final 94. Unreviewed language.
- speaker_consistency passes in all four (window_min en 0.639, hi 0.651, te 0.6, mr 0.594).

No blocking fixes; every reject-class check passes.

## Visual
- Scenes follow narration; Janaka and Shatananda consistent across scenes.
- Scene 1: two small grey figures beside the sage remain (accepted).
- Scene 10: hard horizontal seam between the Ahalya/bow panel and the sage panel; legible, check in motion.
- Scene 11 title small and tight against the dome; legible.
- text_artifacts skipped (tesseract missing); en on-screen text checked by eye.

## Waivable warnings
1. safe_zones (all): scenes 9/10/11 in title zone (0.42/0.36/0.20 vs p90 0.111); artwork, as C0023–C0025.
2. chalk_density (all): scene 11 48.3% vs 3–45%; dense interior, reads cleanly.
3. lint_hook (all): hook 2.5–2.8 s vs 2.2 s lint; under the 3.0 s rule.
4. duration_target (te 56.8, mr 55.27) and mr lint_duration: under 60 s.
5. music_under_speech (en 9.6 dB, hi 11.3 dB vs ≥12): optional music −2–2.5 dB en, −1 dB hi; or waive.
6. narration_asr (te sc6 CER 0.167; mr sc4–6): unreviewed languages, warn-only.
7. character_similarity, text_artifacts: tool/model missing.

## Optional by-ear checks for the owner
- mr scenes 4–6 (CER 0.19/0.18/0.16), scene 4 first.
- te scene 1 (hook, 34% slower than reference) and scene 6; te/mr verse readings.
- Pronunciation of Janaka, Shatananda, Ashvinau in all four.
- en: music masking speech anywhere.
