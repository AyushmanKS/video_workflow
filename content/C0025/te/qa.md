# QA report: C0025-te.mp4

**Verdict: WARN** · 2026-12-08T12:00:22+0530 · report #299

File sha256: `13e371b8c7780006258d41b658ff930717647be8c1ae90ef1f924faa5f336001`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 60/100 NOT PASSED · warn: narration_asr, speech_rate
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 55.0, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.7 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 54.23}
- ✅ **duration** (final/reject) {"seconds": 54.23}
- ✅ **duration_target** (final/warn) {"seconds": 54.23}
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -2.1, "lra": 2.0}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3337, "t0.5": 0.2538} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 11: CER 0.154 length ratio 1.0 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 5.928}
    - scene 4: speech rate +35% vs te reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 25, "window_median": 0.744, "window_min": 0.62, "scene_min": 0.762, "median_f0": 174, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 12.4, "p10_db": 4.2, "voice_gain": 3.515, "frames": 107}
- ✅ **captions** (final/warn) {"groups": 43, "timing": "timeline.json", "engine_version": 3, "tight_info": ["scene 8: 961 px"]}
- ✅ **caption_overflow** (final/reject) {"widest_px": 961, "limit_px": 1020}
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

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0025/te/C0025-te.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
