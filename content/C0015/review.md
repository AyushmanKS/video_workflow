# C0015 "The Childless King" (Ep13): Story QA before G1 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session).

**Verdict:** all five scripts can go to G1 once the one must-fix is done: V1 (the `tumba_light` token). Recommended fixes F1–F3, V2, V3 and V5 are for the owner to decide at G1.

- **Sensitivity plan:** sound; holds in every narration line, title, thumbnail headline and Next card. No womb, pregnancy, birth or "bore" wording; व्यजायत and गर्भतुम्बम् not rendered; the boon is "promised" / "gave a boon"; no title names Asamanja; scenes 7–8 draw only objects and light. Remaining risks: gu and mr use the midwife word for the nurses (F2); the gourd token draws a long bottle gourd on its side (V1).
- **Accuracy:** clean against 1.38.1–24; nothing from later traditions (no Aurva, poison-birth, Haihaya wars, Asamanja-as-yogi or Kapila).
- **Verse card:** 1.38.12 text and pāda split correct.
- **Applied learnings:** A1–A4 tiers and n match `latest_insights.json` (anecdote; no conflicts); no anecdote overrides an approved rule.
- **Language review:** gu, te and mr are `unreviewed-language`; notes on them are not native-level.

## Lint (2026-11-24 22:58; all `warn`, hook only)
| Lang | Estimate | Hook | Card starts | Gourd beat closes | Exile closes |
|---|---|---|---|---|---|
| en | 52.83 s | 2.82 s | 17.5 s | 70% | 89% |
| hi | 51.91 s | 2.78 s | 18.5 s | 69% | 89% |
| gu | 51.17 s | 2.58 s | 17.6 s | 70% | 90% |
| te | 52.40 s | 2.87 s | 18.2 s | 70% | 89% |
| mr | 53.19 s | 2.65 s | 18.5 s | 71% | 90% |

Duration risk: at Ep12's overshoot, gu ≈ 54.5 s and te ≈ 55.2 s (scriptwriter's arithmetic). Rates are still the 2026-11-16 calibration; consider `pipeline lint --calibrate` before voicing.

## Scores (before fixes)
| Lang | Score | Flow | Hook | Accuracy | Sensitivity |
|---|---|---|---|---|---|
| en | 91 | 5/5 | 5/5 | 5/5 | 5/5 |
| hi | 89 | 4/5 | 5/5 | 5/5 | 5/5 |
| gu | 83 | 4/5 | 4/5 | 4/5 | 4/5 |
| te | 86 | 4/5 | 5/5 | 5/5 | 5/5 |
| mr | 84 | 4/5 | 4/5 | 5/5 | 4/5 |

Visual prompt direction 83, about 91 after V1–V6. Hook "A childless king won sixty thousand sons" is a true contradiction (1.38.2, 1.38.19) and pays off the Ep12 card; gu and mr lose a point for the verbless form (narration-style rule). Hindi: no line has more than two commas.

## Accuracy judgements
1. "Grandson" for Anshuman: keep (plain inference from 1.38.22; needed so he is not read as Sagara's son).
2. "For his people's sake": keep (restates पौराणामहिते युक्तः, 1.38.22). gu દેશવટો is broader than पुरात् (F4).
3. "Promised" for the boon: keep (वरं प्रादात् with future-tense content).
4. "won", "loved by all", "mighty", "handsome youths": accept. Scene 5 direct speech is faithful; reported speech fits the series better (F5).

## Sensitivity by language
- **en:** clean.
- **hi:** clean; धाइयों (nurses / foster-mothers) acceptable.
- **gu:** scene 8 દાઈઓએ has the midwife sense (F2). Rest clean.
- **te:** clean (దాదులు, తుంబ నుంచి… వచ్చారు); native check on క్రూరుడు.
- **mr:** scene 8 दायांनी has the midwife sense (F2). Rest clean.
- **Titles, captions, thumbnails:** clean; scene 7 keyword highlight falls on the gourd word (F7).
- **Jars:** recommend A (keep "jars of ghee"). **Gourd word:** low comic risk (the dried-gourd register); the larger risk is visual (V1).
- **Asamanja:** recommend A ("cruel to the city's children, a torment to the good"); B loses gravity; C rejected. The Sarayu in scene 9 is the one visual link to the drowning (V5).
- **Queens and Bhrigu:** tokens unadorned; image risk is jewellery drift and a light held near the body (V6). Bhrigu is rigable.
- **Metadata:** never copy the `sources` notes for 1.38.17 or 1.38.20–21 into descriptions or pinned comments (F10).

## Verse card (scene 5)
एको वंशकरो वास्तु / बहवो वा महाबलाः। / कीर्तिमन्तो महोत्साहाः / का वा कं वरमिच्छति॥ — identical in all five; four 8-syllable pādas; । and ॥ correct. G2: check र्ति, न्तो, त्सा, च्छ in the chalk font.

## Next card, teaser, engagement, loop
- Next card: keep "The Stolen Horse" (1.39.6–8).
- Teaser accurate to 1.38.22–24.
- Engagement line "Which queen chose sixty thousand?": keep on scene 8 (last wonder beat, before the solemn exile).
- Loop: composition; main loop ≈70%, exile beat 89–90%, acceptable for the two-beat shape.
- en TTS "Suggur" drops the final -a and can drift toward "sugar" (F1).

## Numbered fixes
Narration (scriptwriter):
1. F1 (optional, recommended): en `tts` "Suggur" → "Suggura" (scenes 2, 10, 11); check transcripts at G2.
2. F2 (recommended, native check): gu "દાઈઓએ" → "ધાત્રીઓએ"; mr "दायांनी" → "धात्रींनी".
3. F3 (recommended, native check): gu hook "નિઃસંતાન રાજાને સાઠ હજાર પુત્રો થયા."; mr hook "निपुत्रिक राजाला साठ हजार पुत्र झाले." (must stay ≤3.0 s).
4. F4 (optional): gu scene 10 "નગરમાંથી કાઢી મૂક્યો".
5. F5 (optional): scene 5 reported speech in hi, gu, te, mr.
6. F6 (optional): hi scene 8 "हो गए".
7. F7 (optional): scene 7 keyword highlight on the number, not the gourd.
8. F8 (optional): scene 4 `quote_src` "VR 1.38.8".
9. F9 (optional, native): te trim "కానీ" in scene 9 if needed; native checks on "అరవై వేలు", క్రూరుడు, తపించాడు.
10. F10 (packager): keep sensitive `sources` notes out of metadata; pinned-comment Garuda fact (1.38.4) is safe.
11. F11 (record at G1): jars A, Asamanja A, "The Stolen Horse", engagement on scene 8.

Visual (creative director):
12. V1 (must-fix): `tumba_light` → a round dried gourd with a short curved stem, like a tanpura gourd, standing upright, warm golden chalk, round halo, a stream of light rising from its top; rig brightness only, never scale.
13. V2 (optional, recommended): scene 4 single light on the left, cloud of lights on the right (continuity with scenes 6–7).
14. V3 (optional, recommended): scene 4 Sagara seated cross-legged (no kneeling template).
15. V4 (optional): warm palette words in scenes 3, 9, 10 and `asamanja_back` (dark brown shawl).
16. V5 (optional, recommended): scene 9 closed city gate and empty road, no river; sfx `wind`.
17. V6 (optional): scene 6 sari end behind the shoulders, raised forearm free; lights above and in front of the hand.
18. V7 (optional): scene 8 "a long empty pillared hall"; check for no infants or nurses.
19. V8 (image and G2 checks): scene 7 no vegetable, basket, woman or cradle; scene 10 Asamanja small, from behind; scene 1 lights read as a multitude; verse-card conjuncts.

## Waiver requests
None.
