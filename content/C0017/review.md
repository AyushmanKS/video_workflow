# C0017 "Brahma's Answer" (Ep15): Story QA before G1 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session).

**Owner instruction (2026-11-26, in chat):** "no need to apply any sensitivity, stick to the authentic source and show it that way only." This review judges fidelity, not sensitivity.

**Verdict:** all five scripts can go to G1 as they are; no must-fixes. F1–F8 and V1–V8 are recommended or optional.

- **Fidelity:** sound. Every narrated line says what sarga 40 says: burn (दग्धा), slain mighty beings (सत्त्ववन्तश्च सूदिताः), Sagara's anger (समन्युः), Kapila's great anger (रोषेण महताविष्टः), the Hum (हुंकारमकरोत्), heaps of ash (भस्मराशीकृताः). No euphemism, exaggeration or later-tradition addition. Length omissions listed in research/report.md and strategy.md. Small gaps (not softening): gu/te/mr drop "frightened" in scene 2; te scene 3 "that" for "his"; en scene 9 drops "spades"; scene 10 image "stern" vs great anger.
- **Accuracy:** clean against 1.40.1–30; no Vishnu gloss, Ganga descent, Bhagiratha, Puranic Kapila lore or naming of the sea.
- **Verse card:** 1.40.3 text and 4 × 8 pāda split correct and identical in all five.
- **Applied learnings:** A1–A4 tiers and n match `latest_insights.json` (2026-11-26); no anecdote overrides an approved rule.
- **Language review:** gu, te and mr are `unreviewed-language`.

## Lint (main session; all `warn`, hook only)
| Lang | Estimate | Ceiling | Hook | Card starts | Kapila found | Scene 10 ends |
|---|---|---|---|---|---|---|
| en | 52.74 s | ≤53.0 | 2.6 s | 8.2 s | 34.4 s | 90% |
| hi | 51.91 s | ≤52.0 | 2.8 s | 7.8 s | 34.2 s | 90% |
| gu | 51.34 s | ≤51.5 | 2.8 s | 7.8 s | 34.4 s | 91% |
| te | 52.40 s | ≤52.5 | 2.7 s | 8.0 s | 34.4 s | 91% |
| mr | 53.19 s | ≤53.5 | 2.8 s | 8.2 s | 36.0 s | 91% |

## Scores (before fixes)
| Lang | Score | Flow | Hook | Accuracy | Fidelity |
|---|---|---|---|---|---|
| en | 91 | 5/5 | 5/5 | 5/5 | 5/5 |
| hi | 88 | 4/5 | 5/5 | 5/5 | 5/5 |
| gu | 85 | 4/5 | 5/5 | 5/5 | 4/5 |
| te | 83 | 4/5 | 4/5 | 5/5 | 4/5 |
| mr | 84 | 4/5 | 4/5 | 5/5 | 4/5 |

Visual prompts 85, about 91 after V1–V5. Every hook has a finite verb. Hindi: no line has more than two commas.

## Accuracy and fidelity judgements
1. "Burned to heaps of ash" (scene 11): keep (1.40.30 with 1.40.3).
2. "Slew mighty beings" (scene 4): keep (1.40.8).
3. Tool list (scene 9): accept; hi/gu/te/mr name all four, en drops spades for length.
4. The "Hum" (scene 10): keep (हुंकारमकरोत्, रोषेण महताविष्टः).
5. Hook "They called the earth's keeper a thief": keep (1.40.2–3 and 1.40.27–28; the irony is the text's own).
6. Other lines accepted; en "hurried" slightly milder than अभिद्रवन्.
7. "Seated in meditation" is depiction only; scene 10 shows fire from Kapila, scene 11 the stated result.

## By-language notes
- **en:** clean; G2 checks for "Kupila", "Vaasudayva", "Viroopaaksha", "Rusaatulaa", "Suggura", "Hoom".
- **hi:** natural; scene 7 and 9 agent clarity (F1).
- **gu:** scene 2 drops "frightened" (F3); hook agreement ચોર કહ્યો vs કહ્યું (native).
- **te:** scene 3 "ఆ" for "his" (F4); scene 6 విరూపాక్షం… ధరించింది vs విరూపాక్షుడు… ధరించాడు (F5).
- **mr:** scene 2 drops "frightened" (F3); scene 10 हुंकार दिला vs केला (F6).
- Titles, captions, engagement and Next cards match the narration in all five.

## Verse card (scene 3)
कापिलं रूपमास्थाय / धारयत्यनिशं धराम्। / तस्य कोपाग्निना दग्धा / भविष्यन्ति नृपात्मजाः॥ — four 8-syllable pādas; । and ॥ correct; "Valmiki Ramayana 1.40.3 (vulgate)". Early card (about 8 s): accept (55 s two-turn shape; T2 at 34–36 s); compare 8–14 s retention with Ep14 after publishing. G2: check स्था, त्य, ग्नि, ग्धा, ष्य, न्ति, नृ, त्म, final halant.

## Next card, teaser, engagement, loop
- Next card: keep "Anshuman's Search" (1.41.1–5).
- Engagement: keep "How many elephants hold the earth?" on scene 7 (answer: four, 1.40.13–23); pinned comment "In Valmiki's telling, how many elephants hold up the earth? (VR 1.40.13–23)".
- Loop: composition (frame 0 framing with the ash heaps). Main loop close 90–91%: accept.

## Open questions (advice)
1. Brahma: keep lotus and orbs for Ep15 (sarga 40 gives him no form; matches Ep11 and Ep14); decide an anthropomorphic Brahma at series level after verifying a Valmiki description.
2. Thumbnail: keep scene 6 (Virupaksha) with "WHO HOLDS THE EARTH?"; if the burning is wanted, use scene 10 with a short headline and no "ash"/number.

## Numbered fixes
Narration (scriptwriter):
1. F1 (optional, hi): scene 7 "…तीन और दिग्गज थे, पुत्रों ने सबकी परिक्रमा की।"; scene 9 "कपिल को चोर समझ वे कुदाल-हल और पेड़-पत्थर ले उन पर टूट पड़े।"
2. F2 (optional, en): add "spades" only if 0.4 s can be freed.
3. F3 (optional, gu/te/mr): restore "frightened" in scene 2 where length allows.
4. F4 (recommended, te): scene 3 "ఆయన కోపాగ్నికి".
5. F5 (native check, te): scene 6 subject and verb gender.
6. F6 (native check, gu/mr): gu hook agreement; mr हुंकार दिला vs केला.
7. F7 (G2 check): en respellings, Malini on हुंकार, speaker_consistency.
8. F8 (record at G1): owner fidelity instruction; Next card, engagement line, Brahma, thumbnail; pinned comment; packager adds no Vishnu, Ganga, Bhagiratha or sea naming.

Visual (creative director):
9. V1 (recommended, strong): `kapila` "warm brown skin with a soft golden glow, clear chalk-drawn eyes, brows, nose and beard".
10. V2 (recommended): Kapila in warm golden-yellow cloth with a halo; bare neck and wrists; no staff, deerskin, rudraksha, crown or jewellery.
11. V3 (recommended): warm ash colours ("warm pale ash-grey with a faint ochre tint", "warm grey-white smoke wisps"); scene 2 "dark board sky".
12. V4 (recommended): scene 10 fire as "a low wide band of flame no taller than the sage's seated shoulder, spreading flat along the ground to the left edge".
13. V5 (recommended): scene 7 open board between the prince and the elephant's leg; slab below the top third.
14. V6 (optional): scene 10 Kapila "eyes wide open, brows drawn together in great anger, the face still noble".
15. V7 (optional): scene 5 Sagara at the edge of the sacrificial ground; scene 9 rocks and branch carried, not dropped.
16. V8 (image and G2 checks): horse with no bridle; prince a grown man; elephants with four legs and the earth slab; Bhadra ivory not green; no stray diggers, creatures or Western architecture; no skulls, bones or figures in the ash; frame 0 readable muted; verse-card conjuncts; rig-qa before render.

## Waiver requests
None.
