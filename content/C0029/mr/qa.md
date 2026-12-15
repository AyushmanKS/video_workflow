# QA report: C0029-mr.mp4

**Verdict: FAIL** · 2026-12-15T09:37:24+0530 · report #328

File sha256: `80eb5673a442f7f298a56653f3ac3af296430a4ad5e07400d5d9e8223597279d`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 33/100 NOT PASSED · warn: chalk_density, safe_zones
- **Audio** 0/100 NOT PASSED · reject: speaker_consistency · warn: narration_asr, speech_rate, music_under_speech
- **Final** 81/100 NOT PASSED · reject: duration · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 54.66, "basis": "letters"}
- ⚠️ **lint_hook** (story/warn) {}
    - hook scene spoken 2.6 s > 2.2 s
- ✅ **lint_scene_count** (story/warn) {}
- ✅ **lint_scene_length** (story/warn) {}
- ✅ **lint_keywords** (story/warn) {}
- ✅ **lint_digits** (story/warn) {}
- ✅ **lint_quote_src** (story/warn) {}
- ✅ **lint_sources** (story/warn) {}
- ✅ **lint_edition** (story/warn) {}
- ✅ **lint_silences** (story/warn) {}
- ✅ **lint_visual_parity** (story/warn) {}
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 65.77}
- ❌ **duration** (final/reject) {"seconds": 65.77}
    - duration 65.77 s ≥ 60.0 s
- ⚠️ **duration_target** (final/warn) {"seconds": 65.77}
    - duration 65.77 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -14.0, "true_peak_dbfs": -1.9, "lra": 2.7}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3333, "t0.5": 0.3303} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 9: CER 0.194 length ratio 0.97 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
    - scene 2: speech rate -33% vs mr reference
    - scene 3: speech rate -29% vs mr reference
- ❌ **speaker_consistency** (audio/reject) {"windows": 35, "window_median": 0.685, "window_min": 0.54, "scene_min": 0.607, "median_f0": 163, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
    - scene 7 @3.8s: pitch 261 Hz is >7 semitones from median 163 Hz (possible different voice)
    - scene 10 @0.0s: pitch 255 Hz is >7 semitones from median 163 Hz (possible different voice)
- ⚠️ **music_under_speech** (audio/warn) {"median_db": 11.1, "p10_db": 3.0, "voice_gain": 3.679, "frames": 125}
    - speech-band narration only 11.1 dB above the bed (target ≥12 dB)
- ✅ **captions** (final/warn) {"groups": 47, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 827, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 17, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 10}
- ⚠️ **chalk_density** (visual/warn) {}
    - scene 1: chalk density 46.8% outside 3%–45%
    - scene 10: chalk density 45.7% outside 3%–45%
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 2: stroke energy in the title zone (top 12%) 0.15 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0029/mr/C0029-mr.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
