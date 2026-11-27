# C0018 "Anshuman's Search" — Visual and Audio QA before G2 (en, hi, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session). Ep16, Bala Kanda sarga 41, chalk-puppet engine v3. Scene numbers are 1-based (0-based index in brackets). Gujarati is dropped from this episode (owner decision 2026-11-26). te and mr are `unreviewed-language`. The reviewer listened to no audio.

**Basis:** owner standing instruction 2026-11-26 ("authentic, no softening"); judged for fidelity to VR 1.41 (vulgate); no gore beyond the text.

## Automatic verdicts (first render, reports #231–#234)
| Lang | Story | Visual | Audio | Final | Length |
|---|---|---|---|---|---|
| en | 91 · warn lint_hook | 67 · warn safe_zones | 80 · warn music_under_speech | 100 | 53.07 s |
| hi | 91 · warn lint_hook | 67 · warn safe_zones | 80 · warn music_under_speech | 100 | 52.10 s |
| te | 100 | 67 · warn safe_zones | 80 · warn speech_rate | 100 | 49.37 s |
| mr | 91 · warn lint_hook | 67 · warn safe_zones | 60 · warn narration_asr, speech_rate | 100 | 50.10 s |

All reject-class checks pass in all four (format, duration, black_freeze, caption_overflow ≤899 of 1020 px, glyph_coverage, loudness −13.9 LUFS, speaker_consistency: scene minimums en 0.659, hi 0.626, te 0.738, mr 0.708). Rig QA passes, no waivers. No gore; no bodies, bones or figures in the ash; no smoke over the ash; no Western architecture.

## Reviewer scores (before fixes)
| Lang | Visual | Audio |
|---|---|---|
| en | 60 | 76 |
| hi | 58 | 84 |
| te | 59 | 78 |
| mr | 58 | 68 |

## Warnings and waiver notes
| Lang | Check | Waivable | Note |
|---|---|---|---|
| all | safe_zones scene 2 (0.21) | yes | Sagara's crown reaches the title band; en/te legible, hi/mr touch the crown. |
| all | safe_zones scene 7 (0.14) | yes | Garuda's wingtip touches the end of the engagement title; readable. |
| all | safe_zones scene 6 (1.52) | yes | 0.001 over; caption legible. |
| en, hi, mr | lint_hook (2.3–2.8 s) | yes | Inside the ≤3.0 s rule. |
| en | music_under_speech (10.4 dB) | fix preferred | 1.6 dB short; engine-level bed change. |
| hi | music_under_speech (11.3 dB) | yes | 0.7 dB short. |
| te | speech_rate scene 4 (+27%) | after listen | |
| mr | speech_rate scene 11 (+26%) | after listen | Closing line. |
| mr | narration_asr scenes 4, 7, 10 | after listen | परतशील; possibly dropped तेव्हा; यज्ञ heard as "यद्ने" (usual pronunciation). |

## Defects and depiction (fidelity)
- **Anshuman:** grown and faithful in scene 1; reads small beside Sagara in scene 2 (fix 4); photographic in scene 3 (fix 3); painted relief in scene 4 (optional); **a third floating hand in scene 6** (fix 1); **an arrow aimed at Garuda and photographic in scene 7**, which is also the thumbnail (fix 2).
- **Elephants:** stone-grey and ivory, each bearing the earth (slab spans head and back, as accepted in Ep15).
- **Ash:** cold, no smoke, no figures or bones.
- **Horse:** grazing with a light bridle in scene 1; standing with bridle in scene 5 (optional); bridle removed in scene 10.
- **Garuda:** wholly a great eagle-like bird; no torso, arms, crown or jewellery (faithful to 1.41.16).
- **Scene 9:** golden ribbon partially reads as a vision (optional fix 9).
- **Sagara:** at the altar with the horse (no ladle); on an Indian sandstone terrace before warm peaks.
- **Verse card 1.41.18:** प्र, ग्धा, र्ह, प्रा, ज्ञ, षां, लौ, final halant, । and ॥ correct.
- **Titles and cards:** correct; te Next card రాజు to confirm at full size.
- **Engagement question:** on screen only (scripts approved before the new spoken-question rule).

## Puppet motion plan
Logical and safe per §30: heads ≤3°, one forearm ±2.5°, feet and hooves pinned, no idle sway. Cut on purpose: horse head in scene 1 (grass), Garuda's wing lift (head tilt instead), Anshuman's head and forearm in scene 5.

## Numbered fixes
1. Must-fix: scene 6 — remove the floating hand.
2. Must-fix: scene 7 — Anshuman with palms joined, no nocked or loose arrow, chalk style; regenerate the thumbnail; remove the cropped wingtip.
3. Must-fix: scene 3 — Anshuman in chalk style.
4. Should-fix: scene 2 — Anshuman at grown-man scale.
5. Should-fix: en music bed ≥12 dB (engine level).
6. Listen (en): "Cupidila", "Gyuryuda"/"Girouda", "Sagira".
7. Listen (te/mr native checks): te scenes 4, 7, 10; mr hook राख सापडली, scenes 4, 6, 7, 11.
8. Check: te Next card రాజు.
9–13. Optional: scene 9 vision; scene 4 softer chalk; scene 5 horse grazing; crowns clear of titles; Garuda wing colour, slab position.
14. Housekeeping: delete `.prev.wav` takes.

## Actions taken by the main session (2026-11-27)
- Fix 1: scene 6 [5] klein edit (seed 23) — the floating hand removed; two arms, bow and sword.
- Fix 2: scene 7 [6] klein edit (seed 23) — Anshuman with palms joined, no nocked or loose arrow; the thumbnail regenerates from this scene. The figure stays somewhat painted (klein cannot change style).
- Fix 3: scene 3 [2] — two klein attempts could not change the photographic style; original kept (owner to judge).
- Rig QA re-run after the edits: passes, no waivers. All four languages re-rendered; package-lint passes in all four.
- Fixes 4–14: owner listen and choices at G2; fix 5 needs an engine-level music change.
