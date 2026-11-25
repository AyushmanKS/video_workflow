# C0016 "The Stolen Horse" — Visual and Audio QA before G2 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session). Ep14, Bala Kanda sarga 39, chalk-puppet engine v3. Scene numbers are 1-based (0-based index in brackets). gu, te and mr are `unreviewed-language`; notes on them come from Whisper transcripts. The reviewer listened to no audio.

## Automatic verdicts (first render, reports #194–#198, 2026-11-25)
| Lang | Story | Visual | Audio | Final | Length |
|---|---|---|---|---|---|
| en | 91 · warn lint_hook | 33 · warn chalk_density, safe_zones | 80 · warn music_under_speech | 100 | 50.33 s |
| hi | 91 · warn lint_hook | 33 · warn chalk_density, safe_zones | 80 · warn music_under_speech | 100 | 52.50 s |
| gu | 91 · warn lint_hook | 33 · warn chalk_density, safe_zones | 60 · warn narration_asr, speech_rate | 100 | 50.73 s |
| te | 91 · warn lint_hook | 33 · warn chalk_density, safe_zones | 100 | 100 | 49.87 s |
| mr | 91 · warn lint_hook | 33 · warn chalk_density, safe_zones | 40 · warn narration_asr, speech_rate, music_under_speech | 100 | 50.80 s |

All reject-class checks pass in all five (format, duration, loudness −13.9 to −14.0 LUFS, black_freeze, caption_overflow ≤919 of 1020 px, glyph_coverage, speaker_consistency). Speaker scene minimums: en 0.669 (af_heart threshold 0.65, owner-approved calibration), hi 0.696, gu 0.674, te 0.693, mr 0.692 (Malini 0.6). Rig QA passes for all 10 shots, no waivers.

## Reviewer scores (before fixes)
| Lang | Visual | Audio |
|---|---|---|
| en | 78 | 76 |
| hi | 78 | 77 |
| gu | 78 | 70 |
| te | 77 | 82 |
| mr | 78 | 68 |

No sensitivity breach; visual held down by the horse's bridle, the Greek column in scene 4, the mushroom-cloud silhouette in frame 0 and jewellery on the priest.

## Warnings and waiver notes
| Lang | Check | Waivable | Note |
|---|---|---|---|
| all | safe_zones title zone, scenes 3, 4, 10 | yes | Titles legible; scene 4 has no title; scene 10 lotus rays behind "To Brahma". |
| all | chalk_density scene 8 (49.9%) | yes | Dense dug landscape by design; captions legible. |
| all | lint_hook (2.4–2.9 s) | yes | Inside the ≤3.0 s rule. |
| en | music_under_speech (10.3 dB) | yes, fix preferred | 1.7 dB short. |
| hi | music_under_speech (11.0 dB) | yes | 1.0 dB short. |
| mr | music_under_speech (11.9 dB) | yes | 0.1 dB short. |
| gu | speech_rate scene 4 (+28%) | after listen | The theft line. |
| mr | speech_rate scene 11 (+31%) | after listen | Final line; चोर heard as "सोर". |
| gu | narration_asr scene 5 (CER 0.174) | after listen | ઇન્દ્ર not recognisable in the transcript (the reveal word). |
| mr | narration_asr scene 4 (CER 0.161) | after listen | Probably a word-boundary quirk (घेऊन गेली). |

## Defects and depiction
- **Indra:** a faceless storm cloud in scenes 1 and 4; no face, hood, limbs or weapons. Frame 0 silhouette read as a mushroom cloud (fix 3).
- **Horse:** calm in every scene, legs clear, no rearing, no one leading it; wore a bridle (plan V4), with bit and loose reins in scene 4 (fix 4).
- **Scene 4:** a Greek fluted column beside the horse (fix 5).
- **Sons:** lights only; no diggers, tools, weapons, bodies, serpents or blood. A pale shape on the scene 8 rim (fix 2).
- **Stray figures:** none after the klein edits to scenes 9 and 10.
- **Anshuman:** a grown man with a beard and quiver.
- **Gods:** lotus and orbs only; lotus top at about 26% of frame height (minor); sixth orb clipped.
- **Priest:** dignified; wears earrings and a medallion (optional).
- **Loop (scene 11):** empty post with the garland; no horse or figure.
- **Verse card:** ज्ञं, ज्ञि, क्ष, स्था, श्व, final halant and ॥ render correctly.
- **Titles and cards:** engagement title correct in en, hi, mr; te not captured on the sheet; Next card correct in all five.
- **Metadata:** follows the plan; Indra in no title or pinned comment; no harm words; AI disclosure set.

## Puppet motion plan
Logical and safe per §30: heads ±1.5–2°, forearms ±2.5–3° with upper arms pinned, feet and hooves pinned, locked stage. Cues: lightning on "seized", the priest's warning forearm, Sagara's pointing forearm with lights igniting in sequence, staggered lights in the trench and chasm, orbs then the lotus glow. Cut on purpose: horse tail, Sagara's head in scene 2, storm drift, lightning on the verse card, Anshuman's breath. Rig transitions differ from script.json in three shots (fix 13).

## Numbered fixes
1. Owner listen: hi scene 4 राक्षस-सी (heard as राक्षसी).
2. Must-check: pale shape on the scene 8 rim.
3. Should-fix: frame 0 mushroom-cloud silhouette.
4. Should-fix: the horse's bridle and reins, at least in scene 4.
5. Should-fix: the Greek column in scene 4.
6. Listen: gu scene 5 ઇન્દ્ર; gu scenes 2, 4, 7.
7. Listen: mr scene 11 (चोर, pace); mr scenes 4, 7.
8. Listen (en): hook "gods" plural and the tempo step at 2.58 s; scene 4 "raakshusa's"; scene 8 "Rusaatulaa".
9. Listen: hi scene 11 चोर, scene 8 धरती खोदते; te scenes 3 and 10.
10. Check: te engagement title on scene 8.
11. en music bed −2 dB if re-rendering.
12. Optional: priest jewellery, Sagara crown, lotus height, scene 8 pavilion and sprigs, sixth orb.
13. Check: rig vs script transitions in scenes 3, 10, 11.
14. Check: rig-qa ran after the klein edits.
15. Optional: keep "Indra" out of the description's first paragraph.
16. Housekeeping: delete `.prev.wav` takes.

## Actions taken by the main session (2026-11-25)
- Fix 2: full-size crop checked — the pale shape is carved rock; no change.
- Fix 3: frame 0 re-edited (FLUX.2 klein, seed 11): one grey storm cloud with a trailing smoke wisp, no stem or base; horse unchanged.
- Fixes 4 (scene 4) and 5: scene 4 re-edited (seed 23): Greek column removed, bit, bridle and reins removed, lightning ends on empty ground. The bridle in scenes 1 and 3 was kept (slack, attached to nothing; not a leash).
- Fix 14: rig QA re-run after every klein edit, including these; passes, no waivers. All five languages re-rendered with the new stills.
- Fix 16: `.prev.wav` takes deleted.
- Fixes 1, 6–9: left for the owner's listen at G2. Fix 11: not applied (needs an engine-level music change). Fix 13: the rig's transitions take precedence in engine v3, as in Ep11–13.
