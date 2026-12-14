# QA report: C0028-mr.mp4

**Verdict: WARN** · 2026-12-14T23:22:27+0530 · report #320

File sha256: `8e7339602289eb13bc0f9cd6e639a755589b02ce64c9afdf51fe0057a13027e5`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 100/100 PASS
- **Audio** 40/100 NOT PASSED · warn: narration_asr, speech_rate, music_under_speech
- **Final** 94/100 PASS · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 54.51, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 3.0 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 59.27}
- ✅ **duration** (final/reject) {"seconds": 59.27}
- ⚠️ **duration_target** (final/warn) {"seconds": 59.27}
    - duration 59.27 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -2.0, "lra": 3.9}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3387, "t0.5": 0.3442} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 7: CER 0.176 length ratio 0.97 (warn) — listen and regenerate if mispronounced
    - scene 8: CER 0.152 length ratio 0.97 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
    - scene 5: speech rate -35% vs mr reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 31, "window_median": 0.692, "window_min": 0.489, "scene_min": 0.768, "median_f0": 156, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ⚠️ **music_under_speech** (audio/warn) {"median_db": 11.5, "p10_db": 2.2, "voice_gain": 3.719, "frames": 115}
    - speech-band narration only 11.5 dB above the bed (target ≥12 dB)
- ✅ **captions** (final/warn) {"groups": 43, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 776, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 17, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 10}
- ✅ **chalk_density** (visual/warn) {}
- ✅ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0028/mr/C0028-mr.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
