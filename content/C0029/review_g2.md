# C0029 G2 review (reviewer, 2026-12-15)

Inputs: qa.md en #325, hi #329, te #330, mr #333 (all WARN); contact sheets en/hi/te/mr. te/mr are unreviewed-language (no native review; CER warn-only). text_artifacts and character_similarity were skipped because the tools are missing, so the visual check was manual only. The reviewer wrote this text and the main session saved it, because the reviewer has no write access.

## Scores
- en 54.40 s: Story 91 (lint_hook 2.7 s), Visual 85, Audio 100
- hi 50.97 s: Story 91, Visual 85, Audio 60 as quoted (narration_asr scene 4 CER 0.188; music_under_speech 10.8 dB); reviewer score 70
- te 50.70 s: Story 100, Visual 85, Audio 60 as quoted (CER scene 8 0.222; speech_rate scene 9 −28%); reviewer score 65
- mr 48.57 s: Story 91 (lint_hook 2.6 s), Visual 85, Audio 60 as quoted (CER scenes 3/7/9 0.167/0.192/0.233; music_under_speech 10.5 dB); reviewer score 65
- speaker_consistency passes in all four (scene_min 0.768 / 0.628 / 0.679 / 0.648).

## Visual
- The frame-0 hook and the scene-10 bookend loop hold.
- No stray figures or faces. The klein-edited back-row soldiers in still 02 read as hatched background.
- No garbage text; titles are clean in all four languages.
- Verse card 1.53.23: legible and in the right line order. The chalk stick over the end of one line is the draw-in stick, as in C0028.
- Captions sit in the lower third and clear the faces (caption_overflow passes).
- hi/te/mr: the trimmed narration no longer names the silver (scene 6), the feast items or the chariots, which are still drawn. This is accepted.
- The closing question is on screen and spoken in every language.

## Fixes (none blocking)
1. Optional: listen to hi scene 4 and mr scenes 3/7/9 (CER 0.17–0.23) and regenerate only if mispronounced.
2. Optional: te scene 9 is slow (−28%), next to the verse card; acceptable.
3. Optional: lower the music bed about 1.5 dB in hi/mr to clear music_under_speech.
4. Optional: the scene 6 vignette shows silver that is no longer narrated; accepted.

## Recommended waivers
lint_hook (all four), chalk_density (all four; loop scenes 46.8% / 45.7%), safe_zones (all four; scene 2 title zone), narration_asr (te/mr warn-only; hi after a listen), speech_rate (te), music_under_speech (hi/mr, as for C0028).
