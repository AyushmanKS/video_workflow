# QA report: C0027-mr.mp4

**Verdict: WARN** · 2026-12-09T17:08:33+0530 · report #310

File sha256: `6511dc06341a1e4f0b3aa6fab8c2bf50ecf519acd38d6475fd9c129327bd5673`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 0/100 NOT PASSED · warn: near_duplicates, chalk_density, safe_zones
- **Audio** 80/100 PASS · warn: narration_asr
- **Final** 94/100 PASS · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 54.3, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 55.4}
- ✅ **duration** (final/reject) {"seconds": 55.4}
- ⚠️ **duration_target** (final/warn) {"seconds": 55.4}
    - duration 55.40 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -2.1, "lra": 2.5}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3953, "t0.5": 0.3298} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 2: CER 0.235 length ratio 0.82 (warn) — listen and regenerate if mispronounced
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
- ✅ **speaker_consistency** (audio/reject) {"windows": 26, "window_median": 0.703, "window_min": 0.625, "scene_min": 0.635, "median_f0": 194, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 12.7, "p10_db": 1.0, "voice_gain": 3.444, "frames": 105}
- ✅ **captions** (final/warn) {"groups": 43, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 771, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 17, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ⚠️ **near_duplicates** (visual/warn) {"images": 10}
    - scenes 1 and 10: perceptual hash distance 2 bits (< 8)
- ⚠️ **chalk_density** (visual/warn) {}
    - scene 10: chalk density 48.0% outside 3%–45%
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 3: stroke energy in the title zone (top 12%) 0.33 > p90 0.111
    - scene 9: stroke energy in the title zone (top 12%) 0.43 > p90 0.111
    - scene 10: stroke energy in the title zone (top 12%) 0.22 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0027/mr/C0027-mr.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
