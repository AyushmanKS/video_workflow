# C0017 "Brahma's Answer" — Visual and Audio QA before G2 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session). Ep15, Bala Kanda sarga 40, chalk-puppet engine v3. Scene numbers are 1-based (0-based index in brackets). gu, te and mr are `unreviewed-language`. The reviewer listened to no audio.

**Basis:** owner instruction 2026-11-26, "no need to apply any sensitivity, stick to the authentic source and show it that way only". Judged for fidelity to VR 1.40 (vulgate); gore beyond the text is still out.

## Automatic verdicts (first render, reports #215–#219)
| Lang | Story | Visual | Audio | Final | Length |
|---|---|---|---|---|---|
| en | 91 · warn lint_hook | 67 · warn safe_zones | 80 · warn music_under_speech | 100 | 52.13 s |
| hi | 91 · warn lint_hook | 67 · warn safe_zones | 100 | 100 | 51.13 s |
| gu | 91 · warn lint_hook | 67 · warn safe_zones | 40 · warn narration_asr, speech_rate, music_under_speech | 100 | 52.00 s |
| te | 91 · warn lint_hook | 67 · warn safe_zones | 80 · warn speech_rate | 100 | 51.93 s |
| mr | 91 · warn lint_hook | 67 · warn safe_zones | 60 · warn narration_asr, speech_rate | 100 | 52.33 s |

All reject-class checks pass in all five (format, duration, loudness −13.9 to −14.0 LUFS, black_freeze, caption_overflow, glyph_coverage, speaker_consistency: en 0.664 on the owner-approved af_heart threshold 0.65; hi 0.63, gu 0.639, te 0.721, mr 0.722 on Malini 0.6). Rig QA passes, no waivers. No gore beyond the text; no figure in the flames; no bodies, skulls or bones in the ash; no stray figures or Western architecture.

## Reviewer scores (before fixes)
| Lang | Visual | Audio |
|---|---|---|
| en | 64 | 74 |
| hi | 63 | 82 |
| gu | 64 | 70 |
| te | 64 | 80 |
| mr | 63 | 68 |

## Warnings and waiver notes
| Lang | Check | Waivable | Note |
|---|---|---|---|
| all | safe_zones scene 6 (0.31) | yes | The slab's trees reach the title band; title legible in en and te, touches the treetops in hi and mr. |
| all | lint_hook (2.6–2.8 s) | yes | Inside the ≤3.0 s rule. |
| en | music_under_speech (9.5 dB) | fix preferred | 2.5 dB short. |
| gu | music_under_speech (11.7 dB) | yes | 0.3 dB short. |
| gu, te | speech_rate scene 9 (−27% / −26%) | after listen | The four-tool list. |
| mr | speech_rate scene 3 (+33%) | after listen | The verse-card line. |
| gu | narration_asr scene 7 (CER 0.235) | after listen | Spelling-type differences; check ત્રણ. |
| mr | narration_asr scenes 1, 3, 8, 9 | after listen | त्यांनी, जळतील, चरत (grazing), झाडे. |

## Defects and depiction (fidelity)
- **Kapila:** clear chalk face, golden-yellow robe, halo; calm in scenes 1, 8, 9, 11; angry glare on "Hum" (रोषेण महताविष्टः). Minor jewellery.
- **Horse:** unharmed and calm; scene 8 shown standing with reins although the text says grazing (fix 3).
- **Elephants:** Virupaksha stone-grey with the earth slab (slab spans back and head; text says head, 1.40.14 — recorded); Bhadra ivory with a mountain slab.
- **Princes:** grown men in scenes 4, 5, 9. Scenes 6 and 7: photographic figures breaking the chalk style; scene 6 prince holds a bow (fix 1).
- **Scene 9:** a cord from the pole to Kapila's hand, pole tip at his neck (fix 2).
- **Fire and ash:** a ring and band of fire from Kapila; ash heaps with dropped spades — faithful to 1.40.3 and 1.40.30.
- **Brahma:** lotus with orbs (owner-approved choice); clean after the klein edit.
- **Verse card 1.40.3:** स्था, त्य, ग्नि, ग्धा, ष्य, न्ति, नृ, त्म, final halant and ॥ render correctly.
- **Titles and cards:** correct in all five; engagement title complete in all five; Next card correct.
- **Metadata:** states only what the text says; AI disclosure set. Minor: en/hi/te captions say all elephants bore the earth "on their heads" (fix 13).

## Puppet motion plan
Logical and safe per §30: horse head ±1.5°; Kapila breath only (head lift on "Hum" cut); Sagara's forearm ±2.5°; trunk swings 1.5° and 1.0°; flames flare at the "Hum" cue; smoke sways. Cut on purpose: prince forearm in scene 7, horse head in scene 8, Kapila's head lift.

## Numbered fixes
1. Must-fix: scenes 6 and 7 — chalk-style princes; scene 6 joined palms, no bow.
2. Must-fix: scene 9 — remove the cord; weapon short of Kapila; his hands empty.
3. Should-fix: scene 8 — horse grazing, no reins or bit.
4. Should-fix: en music bed ≥12 dB.
5. Should-fix: mr scene 3 regenerate slower if confirmed.
6–10. Listen at G2: en hook "called", Rusatala, "Cupidila", "Hum" intonation; hi पुत्रों, साठ; gu scenes 7, 9, 11; te scene 9 pace; mr scenes 1, 8, 9.
11–13. Optional: horse bridle and cloth (scenes 1, 11), Kapila's jewellery, elephant caparison, pan-like tool, Sagara's anger, slab position; caption wording "on their heads".
14. Housekeeping: delete `.prev.wav` takes.

## Actions taken by the main session (2026-11-26)
- Fix 1: scene 6 [5] klein edit (seed 23): the bow-holding youth replaced by a bearded prince with joined palms. Scene 7 [6]: two klein attempts could not change the prince's photographic style; kept, softened by the chalk conversion (owner to judge).
- Fix 2: scene 9 [8] klein edit (seed 37): cord and pole removed; the prince raises a spade (खनित्र, 1.40.27); Kapila's hands empty in his lap. A faint ghost of the removed pole was inpainted. The prince's arm action was removed from the rig because the arm outline no longer matched the new pose.
- Fix 3: scene 8 [7] klein edit (seed 37): bridle, bit and reins removed; the model would not lower the head to graze (recorded gap).
- Rig QA re-run after the edits: passes, no waivers. All five languages re-rendered.
- Fix 14: `.prev.wav` takes deleted.
- Fixes 4–13: left for the owner's listen and choices at G2; fix 4 needs an engine-level music change.
