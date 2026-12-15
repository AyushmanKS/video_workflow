# QA report: C0029-hi.mp4

**Verdict: FAIL** · 2026-12-15T09:10:22+0530 · report #326

File sha256: `c0540a4854f62fd5abbe103c3858631b85655da4685758920f0e6afa4ece9546`

- **Story** 91/100 PASS · warn: lint_hook
- **Visual** 33/100 NOT PASSED · warn: chalk_density, safe_zones
- **Audio** 40/100 NOT PASSED · warn: narration_asr, speech_rate, music_under_speech
- **Final** 81/100 NOT PASSED · reject: duration · warn: duration_target

- ✅ **lint_duration** (story/warn) {"estimate_s": 52.06, "basis": "letters"}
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
- ✅ **format** (final/reject) {"video": "h264", "audio": "aac", "fps": 30.0, "seconds": 61.77}
- ❌ **duration** (final/reject) {"seconds": 61.77}
    - duration 61.77 s ≥ 60.0 s
- ⚠️ **duration_target** (final/warn) {"seconds": 61.77}
    - duration 61.77 s outside 35–55 s
- ✅ **loudness** (final/reject) {"lufs": -13.9, "true_peak_dbfs": -2.0, "lra": 2.9}
- ✅ **black_freeze** (final/reject) {"black": 0, "freeze": 0}
- ✅ **silence** (final/warn) {"gaps": 0}
- ✅ **first_frame** (final/warn) {"t0.0": 0.3318, "t0.5": 0.3302} — style decision: warn only
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["render-time transcript (heard.json)"]} — digits vs number-words and Whisper spelling quirks inflate CER; review flagged scenes by ear
    - scene 4: CER 0.188 length ratio 0.91 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.114}
    - scene 6: speech rate -31% vs hi reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 32, "window_median": 0.691, "window_min": 0.537, "scene_min": 0.751, "median_f0": 168, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}
- ⚠️ **music_under_speech** (audio/warn) {"median_db": 11.2, "p10_db": 2.7, "voice_gain": 3.508, "frames": 116}
    - speech-band narration only 11.2 dB above the bed (target ≥12 dB)
- ✅ **captions** (final/warn) {"groups": 52, "timing": "timeline.json", "engine_version": 3}
- ✅ **caption_overflow** (final/reject) {"widest_px": 661, "limit_px": 1020}
- ✅ **glyph_coverage** (final/reject) {"texts": 17, "fontset": "mac"}
- ⏭️ **text_artifacts** (visual/warn) {} — tesseract binary not installed (brew install tesseract, Apache-2.0); skipped
- ✅ **near_duplicates** (visual/warn) {"images": 10}
- ⚠️ **chalk_density** (visual/warn) {}
    - scene 1: chalk density 46.8% outside 3%–45%
    - scene 10: chalk density 45.7% outside 3%–45%
- ⚠️ **safe_zones** (visual/warn) {"calibration": {"top_p90": 0.111, "bottom_p90": 1.519, "n": 243}}
    - scene 2: stroke energy in the title zone (top 12%) 0.15 > p90 0.111
- ⏭️ **character_similarity** (visual/warn) {"model_present": false} — DINOv2 similarity is a human flag only; model not present locally and not downloaded

Contact sheet: `/Users/ayushman/Desktop/work/shorts-studio/content/C0029/hi/C0029-hi.qa.png`

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
