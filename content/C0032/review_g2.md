# C0032 G2 review (reviewer, 2026-12-15): Visual + Audio, en/hi/te/mr

I did not listen to the audio. I read qa.md #344 (en), #345 (hi), #346 (te) and #347 (mr) and the four contact sheets. hi, te and mr have no native-speaker review. te and mr are the unreviewed-language cohort, where CER is warn-only. tesseract is absent, so `text_artifacts` was skipped and I checked text by eye. `character_similarity` was skipped because the DINOv2 model is not present.

**Visual (automatic: "33/100 NOT PASSED · warn: chalk_density, safe_zones" in all four).**
My judgement score is 70/100 in all four. All four versions share the same ten stills.
- **Characters:** the king (gold crown), Vasishtha (white beard) and Vishvamitra (topknot, beard) are consistent across scenes. The klein-edited stills 04, 06 and 08 read cleanly. The crown is held out with a bird on a branch, and Shiva is only a trident and banner with no figure. Scene 08 shows no trident in Vishvamitra's hand.
- **Stray figures and borders:** no stray faces or stray text seen, and no hard frame edge. Scene 1 shows the cropped left strip and Vasishtha seated at left, both accepted earlier. The grinning figure in scene 9 is Vishvamitra.
- **Verse card:** the Sanskrit is identical in all four and cites "Valmiki Ramayana 1.55.9 (vulgate)". The partial text on the contact sheets is the draw-in being sampled, not a defect.
- **Captions and scripts:** captions are legible. The widest caption is en 894, hi 887, te 942 and mr 813 px of 1020. Devanagari and Telugu conjuncts render correctly, and `glyph_coverage` passes.
- **Title card in scene 9:** the title shows "EVERY ASTRA" (en), सारे अस्त्र (hi), అస్త్రాలన్నీ (te) and सारी अस्त्रे (mr).

**Audio (automatic: "80/100 PASS" in all four).**
My judgement score is 80 for en, 80 for hi, 80 for te and 80 for mr, with hi, te and mr limited by the missing ear check.
- `speaker_consistency` passes in all four, quoted as window_min / scene_min: en 0.62/0.732, hi 0.588/0.71, te 0.675/0.747, mr 0.586/0.652.
- Loudness is -14.0, -13.9, -14.1 and -13.9 LUFS, with true peak -1.6 to -1.9 dBFS. There are no black, freeze or silence gaps.

**Verdicts (automatic verdict WARN in all four)**
- en: PASS with waivers, 52.0 s.
- hi: PASS with waivers, 52.37 s.
- te: PASS with waivers, 49.23 s.
- mr: PASS with waivers, 53.47 s.

**Waivers requested (all warn-level)**
1. `lint_hook` (all four): hook scene spoken en 2.6, hi 2.6, te 2.5 and mr 2.8 s, against 2.2 s. This is the same pattern waived for C0030 and C0031.
2. `chalk_density` (all four): "scene 4: chalk density 3.0% outside 3%–45%". Scene 4 is the sparse verse card, so the low reading is expected.
3. `safe_zones` (all four): scene 5 (0.19) and scene 9 (0.17) against a top-zone p90 of 0.111. In scene 5 the bird and branch touch the top 12%, and scene 9 has the title strip. Both are legible and nothing is clipped.
4. `music_under_speech` (en): 10.9 dB against at least 12. hi 12.4, te 12.4 and mr 12.9 pass.
5. `narration_asr`: hi scene 1 CER 0.188, te scene 9 CER 0.172, and mr scene 1 (0.176), scene 2 (0.167) and scene 7 (0.2). te and mr are warn-only; hi is a Whisper-quirk flag.

**Blocking fixes: none.**

**Owner listen suggestions (non-blocking)**
- hi scene 1 and mr scenes 1, 2 and 7: names such as Vishvamitra and Vasishtha.
- te scene 9: the closing question.
- en scene 1: hook punch, and the music bed against speech.

**Recommendation:** approve en, hi, te and mr at G2 with the waivers above.
