# QA report: C0019-en.mp4

**Verdict: WARN** · 2026-11-30T21:45:20+0530 · report #259

File sha256: `730beaab48b03c54aacafeaa41549ef864a06d184189447125e86a89e7ad49b1`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 100/100 PASS
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 52.83, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 52.67}
- ✅ **duration** (final/reject) {"seconds": 52.67}
- ✅ **duration_target** (final/warn) {"seconds": 52.67}
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -1.7, "lra": 3.8}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.1429, "t0.5": 0.157} — style decision: warn only
- ✅ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — digits vs number-words and Whisper spelling quirks inflate CER; review flagged scenes by ear
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 12.04}
- ✅ **speaker_consistency** (audio/reject) {"windows": 22, "window_median": 0.755, "window_min": 0.66, "scene_min": 0.713, "median_f0": 193, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 13.1, "p10_db": -1.6, "voice_gain": 3.659, "frames": 87}
- ✅ **captions** (final/warn) {"groups": 50, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 849, "limit_px": 1020}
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

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0019/en/C0019-en.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
