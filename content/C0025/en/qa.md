# QA report: C0025-en.mp4

**Verdict: WARN** · 2026-12-08T11:52:46+0530 · report #297

File sha256: `3dd18fcf981c969cf170da98773bdd2920a8d6c9407100b5cad4c091fb98a304`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 80/100 PASS · warn: music_under_speech
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 53.39, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.8 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 53.8}
- ✅ **duration** (final/reject) {"seconds": 53.8}
- ✅ **duration_target** (final/warn) {"seconds": 53.8}
- ✅ **loudness** (final/reject) {"lufs": -13.9, "true_peak_dbfs": -1.7, "lra": 2.3}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3355, "t0.5": 0.2592} — style decision: warn only
- ✅ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — digits vs number-words and Whisper spelling quirks inflate CER; review flagged scenes by ear
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 12.04}
- ✅ **speaker_consistency** (audio/reject) {"windows": 23, "window_median": 0.757, "window_min": 0.655, "scene_min": 0.724, "median_f0": 203, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ⚠️ **music_under_speech** (audio/warn) {"median_db": 10.5, "p10_db": 0.0, "voice_gain": 3.78, "frames": 91}
    - speech-band narration only 10.5 dB above the bed (target ≥12 dB)
- ✅ **captions** (final/warn) {"groups": 49, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 872, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 18, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 11}
- ✅ **chalk_density** (visual/warn) {}
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 2: stroke energy in the title zone (top 12%) 0.19 > p90 0.111
    - scene 5: stroke energy in the caption zone (bottom 25%) 1.63 > p90 1.519
    - scene 6: stroke energy in the title zone (top 12%) 0.23 > p90 0.111
    - scene 7: stroke energy in the title zone (top 12%) 0.16 > p90 0.111
    - scene 11: stroke energy in the title zone (top 12%) 0.21 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0025/en/C0025-en.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
