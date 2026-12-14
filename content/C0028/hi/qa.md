# QA report: C0028-hi.mp4

**Verdict: WARN** · 2026-12-14T23:20:09+0530 · report #318

File sha256: `2b45cc7766f9912d73522aefec460bdfe7c8f1ba523a195d3bdd5c534091dbcc`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 100/100 PASS
- **Audio** 60/100 NOT PASSED · warn: speech_rate, music_under_speech
- **Final** 94/100 PASS · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 53.38, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.5 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 56.4}
- ✅ **duration** (final/reject) {"seconds": 56.4}
- ⚠️ **duration_target** (final/warn) {"seconds": 56.4}
    - duration 56.40 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -1.9, "lra": 3.1}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3392, "t0.5": 0.346} — style decision: warn only
- ✅ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — digits vs number-words and Whisper spelling quirks inflate CER; review flagged scenes by ear
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.114}
    - scene 5: speech rate -37% vs hi reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 27, "window_median": 0.735, "window_min": 0.535, "scene_min": 0.743, "median_f0": 182, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ⚠️ **music_under_speech** (audio/warn) {"median_db": 10.8, "p10_db": 0.8, "voice_gain": 3.823, "frames": 108}
    - speech-band narration only 10.8 dB above the bed (target ≥12 dB)
- ✅ **captions** (final/warn) {"groups": 47, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 809, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 17, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 10}
- ✅ **chalk_density** (visual/warn) {}
- ✅ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0028/hi/C0028-hi.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
