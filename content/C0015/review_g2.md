# C0015 "The Childless King" — Visual and Audio QA before G2 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session). Ep13, Bala Kanda sarga 38, chalk-puppet engine v3. Scene numbers are 1-based (0-based rig index in brackets). gu, te and mr are `unreviewed-language`; notes on them come from Whisper transcripts, not native listening. The reviewer listened to no audio.

## Automatic verdicts (first render, 2026-11-25)
| Lang | Story | Visual | Audio | Final | Length |
|---|---|---|---|---|---|
| en | 91 · warn lint_hook (2.8 s) | 67 · warn safe_zones | 80 · warn music_under_speech | 100 | 54.30 s |
| hi | 91 · warn lint_hook (2.8 s) | 67 · warn safe_zones | 100 | 100 | 54.33 s |
| gu | 91 · warn lint_hook (2.9 s) | 67 · warn safe_zones | 80 · warn narration_asr | 100 | 53.13 s |
| te | 91 · warn lint_hook (2.9 s) | 67 · warn safe_zones | 100 | 100 | 52.00 s |
| mr | 91 · warn lint_hook (3.0 s) | 67 · warn safe_zones | 80 · warn narration_asr | 100 | 52.97 s |

All reject-class checks pass in all five languages (format, duration, loudness −13.9 to −14.0 LUFS, black_freeze, caption_overflow 776–982 px of 1020, glyph_coverage, speaker_consistency). Speaker window minimums: en 0.648, hi 0.621, gu 0.542, te 0.591, mr 0.573. `text_artifacts` and `character_similarity` did not run. Rig QA passes for every shot with no waivers.

## Reviewer scores (before fixes)
| Lang | Visual | Audio |
|---|---|---|
| en | 74 | 77 |
| hi | 74 | 83 |
| gu | 73 | 71 |
| te | 73 | 81 |
| mr | 74 | 70 |

Visual is held down mainly by the Asamanja figure in scene 10 (fix 1); about 84 after the fix.

## Warnings and waiver notes
| Lang | Check | Waivable | Note |
|---|---|---|---|
| all | safe_zones caption zone, scene 4 (1.55) | yes | Rock and grass under Bhrigu and Sagara; outlined caption stays readable. |
| all | safe_zones caption zone, scene 7 (1.98) | yes | Caption crosses the gourd's lower bulb and pedestal; white outlined text on gold stays legible. |
| all | lint_hook (2.8–3.0 s) | yes | Inside the ≤3.0 s rule; mr exactly 3.0 s (verbless fallback recorded in strategy.md). |
| en | music_under_speech (11.1 dB, target ≥12) | yes, fix preferred | Lower the bed about 1–2 dB. |
| gu | narration_asr scene 11 (CER 0.16) | after listen | Probably a word-boundary quirk; listen to અંશુમાન and સૌનો. |
| mr | narration_asr scenes 3, 5, 8 (CER 0.19 / 0.17 / 0.21) | after listen | Possible ज for झ (hook, scene 8); listen to त्यांनी हिमवानावर, कोणता, धात्रींनी… वाढवले… झाले. |

## Defects and depiction
- **No birth and no infants:** confirmed. Scene 7 [6] is a lamp, an upright gourd and rising sparks; scene 8 [7] an empty pillared hall of jars with flames.
- **Gourd:** upright, warm gold, dignified, not comic; a double-bulb calabash rather than the round tanpura gourd of V1 (optional).
- **Gate (scene 9 [8]):** closed, empty road, no river or figure; two small dark marks on the road (fix 4).
- **Asamanja (scene 10 [9]) — MUST-FIX:** about 27% of frame height, in the foreground beside Sagara, slight build and bare legs; reads as a boy of 8–10, right after "cruel to the city's children".
- **Queens (scene 6 [5]):** no jewellery after the klein edit; sari over the head on both; two arms each; modest. Possible bare-waist sliver under Sumati's blouse (fix 3). "One light against a cloud" does not read (fix 8).
- **Bhrigu:** dignified sage, blessing palm clear; single light left, cloud right (V2 met).
- **Sagara:** crown varies between scenes (optional).
- **Verse card:** Devanagari in all five; र्ति, न्तो, त्सा, च्छ render correctly.
- **Titles and cards:** clean in all five; Next card correct in open board; te scene 8 caption tight (982 px) but passes.
- **Metadata:** follows the plan in all five (no birth or drowning words, foster-mother words in gu/mr, Asamanja in no title, AI disclosure set).

## Puppet motion plan
Logical and safe per §30: heads ≤3°, forearms ≤6°, feet and seated bodies pinned. Cues: Bhrigu's blessing and the two lights on "one queen a son… the other sixty thousand"; the queens' palms in narration order; the gourd glow brightens (never scales); jar glows light row by row; Sagara's letting-go forearm 3.5° at the exile. Cut on purpose: Sagara's head at the gate (crown over the arch), Asamanja's steps, waterfall flow, the queens' separate lights.

## Numbered fixes
1. Must-fix: scene 10 [9] Asamanja reads as a child — redraw small, adult, far up the road (or remove); re-run rig-qa and re-render.
2. Must-listen (owner): mr hook झाले, scenes 3, 5, 8.
3. Must-check: Sumati's waist and collar at full size.
4. Must-check: two dark marks on the gate road.
5. Listen: gu scene 11 and સાઠ in scenes 1, 4, 6, 7.
6. Listen: gu/te/mr scene joins (window minimums below the 0.61 note).
7. Listen: en "Asamunja" (scene 9), "Ayodhyaa"; hi hook निः; te scene 10 ప్రజల.
8. Should-fix (optional): Sumati's orb as a cluster of tiny lights.
9. Should-fix: en music bed −1 to −2 dB if re-rendering.
10. Check: en engagement title legibility; scene 10 title present in en.
11. Check: dip colour into scene 7 (rig `dip` vs script `flash`).
12–14. Optional: gourd shape, Sagara crown, mr hook fallback.
15. Housekeeping: delete the `.prev.wav` takes (never commit media).

## Actions taken by the main session (2026-11-25)
- Fix 1: FLUX.2 klein edit (seed 23) replaced Asamanja with one small adult in a dark brown shawl walking away far up the road inside the gateway; Sagara unchanged.
- Fix 3: Sumati's bare-waist sliver covered with sari cloth by a local pixel patch (klein did not change it); rest of the figure unchanged.
- Fix 4: the two road marks removed (klein, seed 23).
- Rig QA re-run after the edits: passes for every shot, no waivers. All five languages re-rendered with the new stills.
- Fix 15: `.prev.wav` takes deleted.
- Fixes 2, 5, 6, 7: left for the owner's listen at G2. Fix 8: not applied (the rig cut the separate lights; optional). Fix 9: not applied (needs an engine-level music change; the bed is 0.9 dB short).
