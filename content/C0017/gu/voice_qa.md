# QA report: audio-only

**Verdict: WARN** · 2026-11-26T12:30:08+0530 · report #211

- **Story** 91/100 PASS · warn: lint_hook
- **Audio** 50/100 NOT PASSED · warn: narration_asr, speech_rate

- ✅ **lint_duration** (story/warn) {"estimate_s": 51.34, "basis": "letters"}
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
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["QA cache (wav hash)", "whisper large-v3-turbo"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 7: CER 0.235 length ratio 0.94 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 5.808}
    - scene 9: speech rate -27% vs gu reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 23, "window_median": 0.714, "window_min": 0.51, "scene_min": 0.639, "median_f0": 180, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
