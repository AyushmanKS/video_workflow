# Review G2 — C0034 Ep31 "The Ashram Burns" (en/hi/te/mr)

Reviewer (subagent), 2026-12-21. Visual verdict from the en contact sheet; all four languages share the same ten stills. Scores are subjective; automatic verdicts are quoted.

## Scores
- Story (from QA): 91/100 PASS; warn lint_hook (hook spoken 2.5–2.7 s vs 2.2 s soft; inside the 3.0 s rule).
- Visual 80/100: characters consistent (Vishvamitra ochre, Vasishtha white beard/robe) across scenes 1, 6–10; edited stills clean (no stray face, border or trident; scene 8 plain Brahmadanda with light column); scene 10 ash and burned stump, loop match with scene 1 holds; captions legible; verse card (scene 5) clean. character_similarity skipped (model not present).
- Audio: en 80 PASS (music_under_speech), hi 60 (narration_asr, music_under_speech), te 80 PASS (narration_asr), mr 60 (narration_asr, music_under_speech). speaker_consistency pass all four (hi clip 06 and te clip 07 re-voiced; hi scene_min 0.657, te 0.622). Loudness −13.9 to −14.0 LUFS, peaks −1.6 to −2.1 dBFS. te/mr unreviewed-language cohort.

## Per-warning verdicts
- chalk_density (scenes 2 and 10 at 45.9/45.7% vs 45%): waive.
- safe_zones (scene 8 flame crown 0.26 vs p90 0.111; scene 9 0.11): waive scene 9; scene 8 readable, owner to confirm.
- music_under_speech (en 10.3, hi 11.1, mr 11.5 dB vs 12; te 12.2 pass): waive; en optional −2 dB bed.
- narration_asr (hi scene 6 CER 0.175, te scene 4 0.261, mr scene 9 0.214): waive after a listen.
- duration_target (hi 56.43 s): waive (under 60 s) or trim ~1.5 s.

## Fixes
1. Listen to te scene 4 and mr scene 9 (no native reviewer); regenerate if mispronounced.
2. Optional: trim hi ≥1.5 s to get under 55 s.
3. Optional: en music bed −2 dB.
4. Optional: lower the scene 8 flame.
