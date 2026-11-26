# QA report: C0017-mr.mp4

**Verdict: WARN** · 2026-11-26T14:29:33+0530 · report #224

File sha256: `4158b593abf67d9b0273275c28bfe1174d50c1c6786b8799a2b4859ef7ccbde5`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 60/100 NOT PASSED · warn: narration_asr, speech_rate
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 53.19, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 52.33}
- ✅ **duration** (final/reject) {"seconds": 52.33}
- ✅ **duration_target** (final/warn) {"seconds": 52.33}
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -2.1, "lra": 2.9}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.2358, "t0.5": 0.2749} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 1: CER 0.176 length ratio 0.94 (warn) — listen and regenerate if mispronounced
    - scene 3: CER 0.206 length ratio 0.91 (warn) — listen and regenerate if mispronounced
    - scene 8: CER 0.174 length ratio 1.04 (warn) — listen and regenerate if mispronounced
    - scene 9: CER 0.188 length ratio 1.0 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
    - scene 3: speech rate +33% vs mr reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 21, "window_median": 0.698, "window_min": 0.608, "scene_min": 0.722, "median_f0": 196, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 12.6, "p10_db": 4.8, "voice_gain": 3.521, "frames": 101}
- ✅ **captions** (final/warn) {"groups": 38, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 738, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 21, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 11}
- ✅ **chalk_density** (visual/warn) {}
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 6: stroke energy in the title zone (top 12%) 0.31 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0017/mr/C0017-mr.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
