# QA report: C0018-mr.mp4

**Verdict: WARN** · 2026-11-27T12:54:21+0530 · report #238

File sha256: `b256593a9d665d42f24abe27d3815df5905b0910bb5debe0100d65012745bb95`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 67/100 NOT PASSED · warn: safe_zones
- **Audio** 60/100 NOT PASSED · warn: narration_asr, speech_rate
- **Final** 100/100 PASS

- ✅ **lint_duration** (story/warn) {"estimate_s": 53.19, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.3 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 50.1}
- ✅ **duration** (final/reject) {"seconds": 50.1}
- ✅ **duration_target** (final/warn) {"seconds": 50.1}
- ✅ **loudness** (final/reject) {"lufs": -13.9, "true_peak_dbfs": -2.1, "lra": 2.4}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.2372, "t0.5": 0.2642} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 4: CER 0.152 length ratio 0.97 (warn) — listen and regenerate if mispronounced
    - scene 7: CER 0.174 length ratio 0.87 (warn) — listen and regenerate if mispronounced
    - scene 10: CER 0.154 length ratio 1.08 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
    - scene 11: speech rate +26% vs mr reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 20, "window_median": 0.737, "window_min": 0.563, "scene_min": 0.708, "median_f0": 181, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ✅ **music_under_speech** (audio/warn) {"median_db": 13.1, "p10_db": 0.3, "voice_gain": 3.6, "frames": 95}
- ✅ **captions** (final/warn) {"groups": 36, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 846, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 20, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 11}
- ✅ **chalk_density** (visual/warn) {}
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 2: stroke energy in the title zone (top 12%) 0.21 > p90 0.111
    - scene 6: stroke energy in the caption zone (bottom 25%) 1.52 > p90 1.519
    - scene 7: stroke energy in the title zone (top 12%) 0.16 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0018/mr/C0018-mr.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
