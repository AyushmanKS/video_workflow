# C0018 "Anshuman's Search" (Ep16): Story QA before G1 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session).

**Owner instruction (2026-11-26, standing):** "no need to apply any sensitivity, stick to the authentic source and show it that way only." Fidelity is judged, not sensitivity.

**Verdict:** en, hi, gu and mr can go to G1 as they are; te has one must-fix (F1, clarity). F2–F9 and V1–V9 are recommended or optional.

- **Fidelity:** sound — heaps of ash (1.41.12), the cry of grief (1.41.13), no water (1.41.15), lord of birds and maternal uncle (1.41.16), Kapila burned them and worldly water is not fit (1.41.18), Ganga's waters lead the sixty thousand to heaven (1.41.19–20), no decision about Ganga and दिवं गतः (1.41.25–26). Small gaps: hi/gu/mr scene 2 "giving" the bow and sword (F2); gu રડી પડ્યો milder than चुक्रोश (F7); scene 9 image shows the promise as fulfilled (V3).
- **Accuracy:** clean against 1.41.1–26; no Bhagiratha, Dilipa, descent of Ganga, Vishnu gloss, Puranic Garuda lore or sea naming.
- **Verse card:** 1.41.18 text and 4 × 8 split correct in all five.
- **Applied learnings:** tiers and n match `latest_insights.json`; cite `generated_at 2026-11-26T15:27:49+0530` (F3).
- **Language review:** gu, te and mr are `unreviewed-language`.

## Lint (main session)
| Lang | Verdict | Estimate | Ceiling | Hook | Grief turn | Garuda | Scene 9 ends |
|---|---|---|---|---|---|---|---|
| en | warn | 52.58 s | ≤53.0 | 2.82 s | 17.1 s | 24.6 s | 78% |
| hi | warn | 51.75 s | ≤52.0 | 2.62 s | 16.8 s | 25.1 s | 79% |
| gu | warn | 51.34 s | ≤51.5 | 2.24 s | 17.6 s | 25.3 s | 77% |
| te | pass | 51.90 s | ≤52.5 | 2.19 s | 17.7 s | 25.0 s | 78% |
| mr | warn | 53.35 s | ≤53.5 | 2.32 s | 18.4 s | 26.6 s | 78% |

## Scores (before fixes)
| Lang | Score | Flow | Hook | Accuracy | Fidelity |
|---|---|---|---|---|---|
| en | 90 | 5/5 | 5/5 | 5/5 | 5/5 |
| hi | 87 | 4/5 | 5/5 | 5/5 | 4/5 |
| gu | 84 | 4/5 | 5/5 | 5/5 | 4/5 |
| te | 78 | 3/5 | 4/5 | 5/5 | 4/5 |
| mr | 84 | 4/5 | 5/5 | 5/5 | 4/5 |

Visual prompts 84, about 90 after V1–V4. Every hook has a finite verb; no Hindi line has more than two commas.

## Accuracy and fidelity judgements
1. Hook "Anshuman found his uncles as heaps of ash": keep (1.41.12; pays off the Ep15 card).
2. "Uncles" for पितरः: keep.
3. te పినతండ్రులు: not used in the narration (fix the script.md note); the real te issue is that the narration never says whose ash or whom he seeks before scene 7 (F1).
4. Scene 9: narration keeps the future tense; the image should read as a promise (V3).
5. "Giving" vs "take" in hi/gu/mr scene 2 (F2).
6. Other lines accepted.
7. No later traditions.

## Verse card (scene 8)
कपिलेनाप्रमेयेण / दग्धा हीमे महाबलाः। / सलिलं नार्हसि प्राज्ञ / दातुमेषां हि लौकिकम्॥ — four 8-syllable pādas; "Valmiki Ramayana 1.41.18 (vulgate)". G2: check प्र, ग्धा, र्ह, प्रा, ज्ञ, षां, लौ, final halant.

## Next card, teaser, engagement, loop
- Next card: "King Anshuman" (1.42.1) accurate; "The Ganga Quest" only if Ep17 covers the Ganga effort in sarga 42. Owner's choice.
- Engagement: keep "Which river leads them to heaven?" on scene 7; pinned comment "In Valmiki's telling, which river alone could lead Sagara's sons to heaven? (VR 1.41.18–20)".
- Loop: composition, accepted; main loop closes at 77–79% with a stake in the tail.
- Thumbnail: keep scene 7 with "THE KING OF BIRDS" if Garuda renders wholly as a bird; otherwise scene 5.

## Numbered fixes
Narration (scriptwriter):
1. F1 (must-fix, te): scene 2 "సగరుడు కొడుకుల కోసం మనవడిని విల్లు, ఖడ్గంతో పంపాడు." (or hook "అంశుమంతునికి దొరికింది పినతండ్రుల బూడిదే.", ≤2.9 s).
2. F2 (recommended): hi "सगर ने पौत्र को धनुष-तलवार के साथ पुत्रों की खोज में भेजा।"; gu "સગરે પૌત્રને ધનુષ્ય-તલવાર સાથે પુત્રોને શોધવા મોકલ્યો."; mr "सगरांनी नातवाला धनुष्य-तलवारीसह पुत्रांच्या शोधात धाडले."
3. F3 (recommended, docs): strategy.md "en only" says "swift as the wind"; te script.md note; insights citation.
4. F4 (optional, en): scene 9 "Make the offering in Ganga, he said; …".
5. F5 (optional, en): scene 4 "each told him he would return with the horse" (F4 or F5, not both, unless lint allows).
6. F6 (optional, hi): scene 4 "हर एक की परिक्रमा कर पूछा, सबने कहा, तुम अश्व लेकर लौटोगे।"
7. F7 (native check): gu scene 5 પોક મૂકી / ચીસ પાડી and નજીકમાં; gu scene 8 બાળેલાઓને; mr आक्रोश केला; te items.
8. F8 (G2 check): en respellings; Malini on गरुड़ and तर्पण; speaker_consistency.
9. F9 (record at G1): fidelity instruction, Next card, engagement line, thumbnail; packager adds no Bhagiratha, descent of Ganga, Vishnu gloss or sea naming.

Visual (creative director):
10. V1 (recommended, strong): `garuda` prompt "a colossal majestic eagle-like bird, a bird's head, a bird's body and a bird's legs throughout"; name kept in notes only.
11. V2 (recommended): scene 7 "both great wings raised up and back above its body, the far wing visible above the near wing, talons gripping the rock".
12. V3 (recommended): scene 9 as a vision — "a broad ribbon of warm golden-white river water drawn in faint dashed chalk strokes like a vision, just touching the near edge of the heaps", "a few warm golden points of light beginning to rise".
13. V4 (recommended): cold ash in scenes 1, 5, 9 ("cold ash, the embers long dead, no smoke"); rig smoke → dust drift; scene 5 overlay `dust`.
14. V5 (optional): no "at dusk" underground; "lit by warm amber light, rock walls rising on both sides".
15. V6 (recommended): "a sword in a plain brown scabbard at his left hip" in every Anshuman scene; keep the token's quiver (Ep14 continuity).
16. V7 (optional): scene 11 "square carved sandstone pillars with lotus motifs, a flat stone roofline".
17. V8 (optional): scene 3 Anshuman at least a third of frame height.
18. V9 (image and G2 checks): chalk style; no bridle; Garuda wholly a bird in warm golds; no figures in the ash; no stray worshippers; Anshuman grown; elephants with slabs; warm peaks; frame 0 muted; verse-card conjuncts; rig-qa.

## Waiver requests
None.
