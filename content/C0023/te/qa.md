# QA report: C0023-te.mp4

**Verdict: WARN** · 2026-12-02T03:10:13+0530 · report #291

File sha256: `16a2c7e9b9ebdd20e70afeefcf1ae4e2fd2afe8486e52622cf41491f40a3d42d`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 80/100 PASS · warn: narration_asr
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 54.5, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 53.5}
- ✅ **duration** (final/reject) {"seconds": 53.5}
- ✅ **duration_target** (final/warn) {"seconds": 53.5}
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -2.1, "lra": 2.8}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.2329, "t0.5": 0.2423} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 2: CER 0.167 length ratio 1.0 (warn) — listen and regenerate if mispronounced
    - scene 3: CER 0.231 length ratio 0.96 (warn) — listen and regenerate if mispronounced
    - scene 4: CER 0.167 length ratio 0.97 (warn) — listen and regenerate if mispronounced
    - scene 5: CER 0.227 length ratio 0.95 (warn) — listen and regenerate if mispronounced
- ✅ **speech_rate** (audio/warn) {"reference_letters_per_s": 5.928}
- ✅ **speaker_consistency** (audio/reject) {"windows": 25, "window_median": 0.745, "window_min": 0.626, "scene_min": 0.721, "median_f0": 190, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 14.2, "p10_db": 3.7, "voice_gain": 3.48, "frames": 102}
- ✅ **captions** (final/warn) {"groups": 44, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 886, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 18, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 11}
- ✅ **chalk_density** (visual/warn) {}
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 3: stroke energy in the title zone (top 12%) 0.14 > p90 0.111
    - scene 6: stroke energy in the title zone (top 12%) 0.34 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0023/te/C0023-te.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
