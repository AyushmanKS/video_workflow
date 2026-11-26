# QA report: audio-only

**Verdict: WARN** · 2026-11-26T12:30:19+0530 · report #212

- **Story** 91/100 PASS · warn: lint_hook
- **Audio** 50/100 NOT PASSED · warn: narration_asr, speech_rate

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
- ⚠️ **narration_asr** (audio/warn) {"transcripts": ["QA cache (wav hash)", "whisper large-v3-turbo"]} — CER is warn-only for this language until Indic ASR is validated
    - scene 1: CER 0.176 length ratio 0.94 (warn) — listen and regenerate if mispronounced
    - scene 3: CER 0.206 length ratio 0.91 (warn) — listen and regenerate if mispronounced
    - scene 8: CER 0.174 length ratio 1.04 (warn) — listen and regenerate if mispronounced
    - scene 9: CER 0.188 length ratio 1.0 (warn) — listen and regenerate if mispronounced
- ⚠️ **speech_rate** (audio/warn) {"reference_letters_per_s": 6.037}
    - scene 3: speech rate +33% vs mr reference
- ✅ **speaker_consistency** (audio/reject) {"windows": 21, "window_median": 0.698, "window_min": 0.608, "scene_min": 0.722, "median_f0": 196, "calibration": "2026-11-16: 2.5s windows — consistent voice min 0.61 / known-mixed median 0.46 (50% < 0.5); 1s clips are unreliable (same voice down to 0.57)"}

Manual review still required: character consistency, visual defects / wrong illustrations, storytelling quality, native-speaker listen for non-English
