# C0022 G2 review (reviewer agent, 2026-12-01)

en, hi, mr (te pending re-voice of scene 8 for speaker_consistency).

Scores: en WARN, Story 91, Visual 67, Audio 80, Final 100. hi WARN, 91/67/80, Final 94. mr WARN, 91/67/80, Final 100. speaker_consistency passes (scene_min en 0.815, hi 0.606, mr 0.672). mr is the unreviewed-language cohort.

Visual: no stray figures, no faces on Shiva (featureless silhouette with trident and crescent in scenes 5–6, no kneeling figure); one serpent around Mandara; no figure on the vessel; verse legible with "1.45.38 (vulgate)"; captions legible in the lower third. Scene 4 smoke is fire-coloured but the outline is still mushroom-like (owner call). OCR not run (tesseract missing).

Waiver suggestions:
- lint_hook (2.9/2.5/2.6 s vs 2.2 s): first reveal inside the 3.0 s rule.
- music_under_speech (en 11.7 dB vs 12): 0.3 dB miss, warn-only.
- narration_asr (hi scene 7; mr scenes 1, 7, 9): Whisper CER noise on Indic; owner listen recommended for hi 7, mr 1/9.
- safe_zones (scenes 3, 4, 7): art-driven; no caption/title collision.
- duration_target (hi 56.30 s): under the 60 s hard limit.

Blocking fixes: none.

## te (after re-voicing scene 8)
QA #288 WARN, Final 94; speaker_consistency passes (window_min 0.545, scene_min 0.601). Telugu captions legible, inside the lower safe area, no garbled glyphs; verse slide clean. Waivable: safe_zones (same art), lint_hook (2.9 s, under 3.0 s rule), speech_rate (scene 3 slow beat, warn-only). duration_target 56.63 s needs an explicit owner decision (under 60 s; trim scene 3 or 9 by ~2 s if strict). te is unreviewed-language; audio not listened to by the reviewer.
