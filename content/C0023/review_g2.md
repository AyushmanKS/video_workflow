# C0023 G2 review (reviewer agent, 2026-12-02)

en, hi, te, mr. All four verdicts are WARN. te and mr are unreviewed-language: no native speaker has reviewed them and no audio was listened to. The review covers the contact sheets and qa.md only.

## Scores (automatic verdicts)
- en #289: Story 91, Visual 67, Audio 80, Final 100 (54.6 s)
- hi #290: Story 91, Visual 67, Audio 100, Final 94 (55.6 s)
- te #291: Story 91, Visual 67, Audio 80, Final 100 (53.5 s)
- mr #292: Story 91, Visual 67, Audio 80, Final 94 (55.9 s)
- speaker_consistency passes in all four (scene_min en 0.764, hi 0.674, te 0.721, mr 0.665). window_min is hi 0.515 and mr 0.519: above the 0.5 mixed-voice line, below the 0.61 calibration floor.

## Visual
- Indra appears only as the golden orb with lightning threads. There is no human Indra.
- The cutting (scene 06) is symbolic light only: no gore and no figure in the womb.
- Kashyapa appears in scenes 01–02 (seated, then standing), consistent with the script.
- In the scene 09 tile, the small figure under the seven wind ribbons is Diti. The klein edit removed the stray figure.
- The verse card 1.46.20 is legible on the full card (mr tile). The en, hi and te tiles were captured mid draw-in.
- Chalk nib icons on the puppets are transient draw-in marks.
- Captions sit in the lower third with no overlap of key art. The en and hi caption text matches the script.
- The next card "Ahalya's Ashram" is script/publish metadata only. The engine draws no end-card frame, as in earlier episodes.
- OCR was not run (tesseract missing).

## Rig
10 shots, rig-qa passes with no waivers. There are head nods for Diti (00, 08, 10) and Kashyapa (01, 02), plus glows on the orb, the seed of light (04) and the seven sparks (06). Nods in 02 (Diti), 03 and 04 were dropped because they tore strokes.

## Suggested waivers
1. lint_hook (en 2.7 s, hi 2.8 s, te 2.9 s, mr 2.8 s vs the 2.2 s advisory): under the 3.0 s rule.
2. safe_zones (scenes 3 and 6, art reaches the title zone): no caption or title collides.
3. music_under_speech (en median 11.8 dB vs ≥12): a 0.2 dB miss, warn-only.
4. duration_target (hi 55.60 s, mr 55.90 s): over the 55 s target, under the 60 s hard limit. Owner decision.
5. narration_asr (te scenes 2/3/4/5, mr scenes 6/9; CER 0.15–0.23): warn-only for these languages. Owner listen suggested for te scenes 3 and 5 and mr scenes 6 and 9.

## Blocking fixes
None.
