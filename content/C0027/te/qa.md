# QA report: C0027-te.mp4

**Verdict: WARN** · 2026-12-09T17:05:25+0530 · report #309

File sha256: `95f4e0b0f2a0a691b72a0fb39eff8babf3a718e1f50d12c23d5464c6ffd8f9e6`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 0/100 NOT PASSED · warn: near_duplicates, chalk_density, safe_zones
- **Audio** 80/100 PASS · warn: narration_asr
- **Final** 94/100 PASS · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 52.87, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 56.1}
- ✅ **duration** (final/reject) {"seconds": 56.1}
- ⚠️ **duration_target** (final/warn) {"seconds": 56.1}
    - duration 56.10 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -1.9, "lra": 3.1}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3965, "t0.5": 0.3251} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 1: CER 0.176 length ratio 1.0 (warn) — listen and regenerate if mispronounced
    - scene 9: CER 0.261 length ratio 1.0 (warn) — listen and regenerate if mispronounced
    - scene 10: CER 0.194 length ratio 1.0 (warn) — listen and regenerate if mispronounced
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 5.928}
- ✅ **speaker_consistency** (audio/reject) {"windows": 27, "window_median": 0.728, "window_min": 0.59, "scene_min": 0.712, "median_f0": 177, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 13.5, "p10_db": 0.4, "voice_gain": 3.405, "frames": 105}
- ✅ **captions** (final/warn) {"groups": 44, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 907, "limit_px": 1020}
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

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0027/te/C0027-te.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
