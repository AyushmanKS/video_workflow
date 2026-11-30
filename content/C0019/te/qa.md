# QA report: C0019-te.mp4

**Verdict: WARN** · 2026-11-30T22:10:26+0530 · report #261

File sha256: `e160f5a7f7a9cf65d596d28c90fdedd2488347a27b658ec275e67364073ac66b`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 100/100 PASS
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 50.38, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.9 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 52.5}
- ✅ **duration** (final/reject) {"seconds": 52.5}
- ✅ **duration_target** (final/warn) {"seconds": 52.5}
- ✅ **loudness** (final/reject) {"lufs": -13.9, "true_peak_dbfs": -1.9, "lra": 3.0}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.1421, "t0.5": 0.1559} — style decision: warn only
- ✅ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 5.928}
- ✅ **speaker_consistency** (audio/reject) {"windows": 23, "window_median": 0.726, "window_min": 0.561, "scene_min": 0.678, "median_f0": 164, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 12.7, "p10_db": 0.3, "voice_gain": 3.609, "frames": 101}
- ✅ **captions** (final/warn) {"groups": 39, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 877, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 19, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 11}
- ✅ **chalk_density** (visual/warn) {}
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 7: stroke energy in the title zone (top 12%) 0.12 > p90 0.111
    - scene 7: stroke energy in the caption zone (bottom 25%) 1.64 > p90 1.519
    - scene 8: stroke energy in the caption zone (bottom 25%) 1.91 > p90 1.519
    - scene 9: stroke energy in the title zone (top 12%) 0.16 > p90 0.111
    - scene 11: stroke energy in the title zone (top 12%) 0.14 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0019/te/C0019-te.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
