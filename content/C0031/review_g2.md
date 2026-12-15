# C0031 G2 review (reviewer, 2026-12-15) — Visual + Audio, en/hi/te/mr

Not listened by ear: qa.md #339 en, #340 hi, #343 te, #342 mr and the four contact sheets. No native-speaker review of hi/te/mr; te/mr CER warn-only; tesseract absent (text_artifacts skipped, text checked by eye).

**Visual 67/100 NOT PASSED in all four, only warn `chalk_density`** (scene 1: chalk density 47.0% outside 3%–45%). Chalk style consistent across the 10 scenes; the king (gold crown), Vasishtha (white beard) and Shabala recognisable throughout. Still 04 (klein edit) clean: Yavana ranks readable, no oversized king, no stray faces. Still 09 (seed 1109) has the princes, the sage and the cow, no hard frame edge. Captions legible (widest en 797, hi 740, te 907, mr 823 px of 1020). Devanagari and Telugu conjuncts render; Sanskrit verse card identical in all four with the 1.55.2 (vulgate) citation. Draw-in chalk props over the verse text and the "HIS ARMY" title are sampling-time artifacts, not defects.

**Audio 80/100 PASS (en, te, mr), 100/100 PASS (hi).** speaker_consistency passes: window min / scene min en 0.605/0.708, hi 0.55/0.674, te 0.647/0.719 (clip 08 re-voice consistent), mr 0.607/0.771. Loudness -14.0 LUFS (mr -13.9), true peak -1.2 to -1.8 dBFS. No black, freeze or silence gaps.

**Verdicts (automatic verdict WARN in all four)**
- en: PASS with waivers. 51.83 s.
- hi: PASS with waivers. 58.13 s.
- te: PASS with waivers. 58.87 s.
- mr: PASS with waivers. 55.10 s; owner listen to scenes 5 and 9.

**Waivers requested (all warn-level)**
1. `chalk_density` (all four): scene 1 at 47.0% against a 45% cap. It is the dense establishing frame and reads clearly.
2. `lint_hook` (en 2.6, te 2.7, mr 2.6 s against 2.2 s): same pattern waived for C0030. hi passes.
3. `duration_target` (hi 58.13, te 58.87, mr 55.10 s): warn-level miss of the 35–55 s target, all under the 60 s hard limit.
4. `music_under_speech` (en only): 10.6 dB against at least 12. hi 12.5, te 13.1, mr 13.0 pass.
5. `speech_rate` (te): scene 9 is 27% slower than the te reference. It is the closing question, likely a slow delivery.
6. `narration_asr` (mr): scene 5 CER 0.161, scene 9 CER 0.233. CER is warn-only.

**Blocking fixes: none.**

**Optional notes (non-blocking, accepted)**
1. Still 03: Shabala is large and central rather than small at the top right.
2. Still 05: Vasishtha has folded hands rather than a raised palm.
3. Still 09: the bottom empty band is about 17%, so the caption sits inside the picture.
4. hi/te/mr: the verse/title card holds through the following identical shot; fine for verse-slide timing.

**Owner listen suggestions**
- mr scenes 5 and 9: names. Regenerate only if a mispronunciation is audible.
- te scene 9: pacing, and that the clip 08 seam is inaudible.
- hi and te endings: closing question not clipped near 58–59 s.
- en scene 1: hook punch, and the music bed against speech (10.6 dB).

**Recommendation:** approve en, hi, te, mr at G2 with the waivers above.
