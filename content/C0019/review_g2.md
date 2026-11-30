# C0019 "Bhagiratha's Tapas" — Visual and Audio QA before G2 (en, hi, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session). Ep17, Bala Kanda sarga 42, chalk-puppet engine v3. Scene numbers are 1-based. Gujarati is dropped. te and mr are `unreviewed-language`. The reviewer listened to no audio.

**Basis:** owner standing instruction 2026-11-26 ("authentic, no softening"); judged for fidelity to VR 1.42 (vulgate).

## Rebuild before G2 (main session, 2026-11-30)
The Nov 28 Copilot build was stale against the re-approved scripts, so the episode was rebuilt:
- All four languages re-voiced. Hindi scene 9 (pitch drop) and Telugu scene 4 (similarity 0.56) were regenerated, best of up to 6 takes.
- Stray figures removed with klein edits in scenes 1, 7, 9 and 11. In scene 8, Brahma had been drawn as a crowned one-faced man; that figure was replaced by Bhagiratha kneeling before a single lotus emblem.
- rig.json rewritten for the new images (rig-qa passes in all four, no waivers). All four rendered.

## Automatic verdicts (reports #259–#262)
| Lang | Story | Visual | Audio | Final | Length |
|---|---|---|---|---|---|
| en | 91 · warn lint_hook | 67 · warn safe_zones | 100 | 100 | 52.67 s |
| hi | 91 · warn lint_hook | 67 · warn safe_zones | 100 | 100 | 53.13 s |
| te | 91 · warn lint_hook | 67 · warn safe_zones | 100 | 100 | 52.50 s |
| mr | 91 · warn lint_hook | 67 · warn safe_zones | 80 · warn narration_asr | 100 | 53.53 s |

All reject-class checks pass.
- **speaker_consistency scene minimums:** en 0.713, hi 0.65, te 0.678, mr 0.706.
- **Loudness:** −13.9 to −14.0 LUFS.
- **music_under_speech:** passes everywhere (12.3–13.1 dB).

## Reviewer scores (before fixes)
| Lang | Visual | Audio |
|---|---|---|
| en | 74 | 85 |
| hi | 72 | 85 |
| te | 72 | 80 |
| mr | 72 | 68 |

## Warnings and waiver notes
| Lang | Check | Waivable | Note |
|---|---|---|---|
| all | safe_zones scenes 7, 8, 9, 11 | yes | Lotus, orbs, embers and the kneeling figure's legs near the bands; titles and captions legible. |
| all | lint_hook (2.6–2.9 s) | yes | Inside the ≤3.0 s rule. |
| mr | narration_asr scenes 7, 9, 10 | after listen | Warn-only for mr; scene 10 is the Shiva line. |

## Defects and depiction (fidelity)
- **Figures:** no stray figures in any language; one human figure per scene. Brahma is never drawn as a human: lotus emblem, with orbs for the gods.
- **Bhagiratha:** consistent across scenes. In scene 9 his palm is held up under the lotus rather than joined as scripted (optional).
- **Dilipa (scene 4):** no decision on Ganga; dies of illness, spoken only, nothing shown (1.42.5–10).
- **Anshuman (scenes 2–3):** enthroned, then in tapas on the peak (1.42.2–4).
- **Five-fire tapas (scene 6):** faithful to 1.42.13. Scene 1 shows only four lamps.
- **Scene 8:** no ash or Ganga vision on screen; lotus-only convention.
- **Verse card VR 1.42.24:** conjuncts, । and ॥ correct.
- **Titles and closing question:** correct in all four; the last spoken line is a question in every language.

## Numbered fixes
1. Should-fix: scene 1 shows four lamps, not five.
2. Should-fix: the thumbnail (scene 1) has four fires under a "FIVE FIRES" title, and the joined hands overlap the series line.
3. Should-fix: scene 8 has no ash or Ganga vision.
4. Check: Hindi scene 2 title contrast on the canopy.
5. Optional: scene 9 gesture.
6–7. Check at full size: mr scene 2 title; the verse card, the Next card and the scene 11 title.
8. Listen (owner/native): mr scenes 7, 9, 10; mr and te hook and closing question.
9. Housekeeping: `.prev` takes.

## Actions taken by the main session (2026-11-30)
- **Fixes 1–2:** all four thumbnails rebuilt from scene 6 (the five-fire tapas, fires around him). Titles render correctly and nothing overlaps the series line. script.json is unchanged, so G1 still holds. Scene 1 keeps its four lamps; they are the opening's lamps, not the tapas fires.
- **Fix 3:** kept as the lotus-only convention (owner to judge).
- **Fixes 4–8:** left for the owner's G2 watch and listen.
- **Packaging:** packager wrote publish.json for all four; `promo --apply` found the promo lines already present. The te YouTube title was changed to "భగీరథ తపస్సు: …" so the searchable name matches a tag; package-lint now passes in all four.
- **Ep16 pinned comment (already published):** it says "Next, Episode 17: King Anshuman"; the actual Ep17 is Bhagiratha's Tapas. Not changed; owner's call.
