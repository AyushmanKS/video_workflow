# C0016 "The Stolen Horse" (Ep14): Story QA before G1 (en, hi, gu, te, mr)

Reviewer: independent `reviewer` agent (read-only; saved by the main session).

**Verdict:** all five scripts can go to G1 once one must-fix is done: V1 (scene 4 camera `shake` in a puppet shot). F1–F9 and V2–V7 are recommended or optional.

- **Sensitivity plan:** sound; holds in every narration line, title, thumbnail, engagement card and Next card. No word for killing, striking, slaying, blood or death; वध्यमानानाम्, वध्यन्ते जलचारिणः, हिंसन्ति and हर्तारं जहि not rendered. Indra named in no title, thumbnail or Next card. The horse is calm; the sons are lights only. Remaining risks: the storm token's "cloaked figure" wording and contrast (V2), the word "horse" in the scene 11 prompt (V3), te hook verb register (F5), "राक्षसी आकृति" heard as "demoness" (F3).
- **Accuracy:** clean against 1.39.1–26; no Kapila, ashes, Patala hermitage, motive for Indra, ashvamedha count or naming of the sea. One framing gap: scene 11 is "told as the gods' report" only in en (F1).
- **Verse card:** 1.39.7cd–8ab text and pāda split correct and identical in all five.
- **Applied learnings:** A1–A4 tiers and n match `latest_insights.json` (2026-11-25); no anecdote overrides an approved rule.
- **Language review:** gu, te and mr are `unreviewed-language`; notes on them are not native-level.

## Lint (main session; all `warn`, hook only)
| Lang | Estimate | Hook | Card starts | Payoff spoken | Scene 10 ends |
|---|---|---|---|---|---|
| en | 51.00 s | 2.41 s | 18.5 s | ≈86% | 90% |
| hi | 49.30 s | 2.45 s | 18.5 s | ≈86% | 91% |
| gu | 50.13 s | 2.58 s | 18.7 s | ≈87% | 91% |
| te | 48.86 s | 2.70 s | 18.5 s | ≈86% | 91% |
| mr | 52.36 s | 2.65 s | 19.7 s | ≈87% | 91% |

## Scores (before fixes)
| Lang | Score | Flow | Hook | Accuracy | Sensitivity |
|---|---|---|---|---|---|
| en | 92 | 5/5 | 5/5 | 5/5 | 5/5 |
| hi | 88 | 4/5 | 5/5 | 5/5 | 5/5 |
| gu | 85 | 4/5 | 5/5 | 5/5 | 5/5 |
| te | 83 | 4/5 | 4/5 | 5/5 | 4/5 |
| mr | 84 | 4/5 | 4/5 | 5/5 | 5/5 |

Visual prompt direction 84, about 91 after V1–V4. Every hook has a finite verb. Hindi: no line has more than two commas.

## Accuracy judgements
1. "King of gods" in the hook: keep (plain identification of Vasava; "stole" renders अपाहरत्; "thief" is never applied to Indra in narration).
2. Reveal structure, scenes 4–5: keep (what was seen, then the text's own fact over the card).
3. "Took every creature for the thief": keep in en; hi/gu/te/mr drop the gods' framing (F1).
4. Other lines (Rama's forefather, Himavan and the Vindhyas, grandson, guarded, holy day, broken rite, sea-girt, thunderbolt arms to Rasatala, the earth cried out, cries from serpents and beings below, the whole earth dug up): accepted.

## Sensitivity by language
- **Indra:** recommend option A (text's own terms, honorific kept in hi/gu/mr, no motive or mockery).
- **Digging and harm:** recommend option A ("The earth cried out, and cries rose from serpents and beings below"); आर्तनाद in hi/gu/te/mr acceptable.
- **en:** clean. **hi, gu, mr:** clean; "राक्षसी आकृति" ambiguity (F3). **te:** దొంగిలించాడు is the most colloquial theft verb (F5); కాపలా కాశాడు has a watchman register (F6). **mr:** देवराजाने non-honorific (F8).
- Titles, captions, thumbnails, engagement and Next cards clean in all five.

## Verse card (scene 5)
तस्य पर्वणि तं यज्ञं / यजमानस्य वासवः। / राक्षसीं तनुमास्थाय / यज्ञियाश्वमपाहरत्॥ — four 8-syllable pādas; । and ॥ correct; source "1.39.7–8 (vulgate)". G2: check ज्ञं/ज्ञि, क्ष, स्था, श्व and the final halant in the chalk font.

## Next card, teaser, engagement, loop
- Next card: keep "Brahma's Answer" (1.40.1; no Kapila).
- Teaser accurate to 1.39.25–26.
- Engagement: keep "Which god stole the horse?" on scene 8 (answer in scene 5).
- Loop: composition (empty post where the horse stood).
- Payoff at 86–87%, scene 10 ends 90–91%: accept.
- en respellings sound; check "Rusaatulaa" at G2 (F9).

## Numbered fixes
Narration (scriptwriter):
1. F1 (recommended): scene 11 in hi/gu/te/mr — restore the gods' report framing (hi "देवताओं ने कहा, सगर के पुत्र हर प्राणी को चोर समझ रहे हैं।"; gu "દેવોએ કહ્યું, સગરપુત્રો દરેક જીવને ચોર માને છે."; te "సగర పుత్రులు ప్రతి జీవినీ దొంగగానే భావిస్తున్నారని దేవతలు చెప్పారు."; mr "देव म्हणाले की सगरपुत्र प्रत्येक जीवालाच चोर समजत आहेत.").
2. F2 (recommended): scene 10 in hi/gu/mr — cause instead of comma splice (hi "सारी धरती खुदती देख घबराए देवता ब्रह्मा के पास गए।"; gu "આખી ધરતી ખોદાતી જોઈ ગભરાયેલા દેવો બ્રહ્મા પાસે ગયા."; mr "सारी पृथ्वी खणली जाताना पाहून घाबरलेले देव ब्रह्मदेवांकडे गेले.").
3. F3 (optional): scene 4 राक्षस-सी आकृति / રાક્ષસ જેવી આકૃતિ / राक्षसासारखी आकृती.
4. F4 (optional): hi scene 3 "सगर के पौत्र अंशुमान".
5. F5 (recommended, native): te hook "దేవరాజే రాజు అశ్వాన్ని అపహరించాడు." (≤3.0 s); optionally the scene 8 card "అశ్వాన్ని అపహరించిన దేవుడెవరు?".
6. F6 (recommended, native): te scene 9 "నాగుల, జీవుల ఆర్తనాదం"; te scene 3 "యాగాశ్వాన్ని రక్షించాడు" (optional).
7. F7 (optional, native): mr scene 2 "सगर यांनी"; mr scene 6 reported speech; mr scene 9 "नागांचा आणि जीवांचा".
8. F8 (optional, native): mr hook "देवराजांनी"; gu scene 3 "રક્ષા કરતો હતો."
9. F9 (G2 check): en transcripts for "Rusaatulaa", "Unshumaan", "raakshusa", "Suggura".
10. F10 (record at G1): Indra A, digging A, "Brahma's Answer", "Which god stole the horse?". Packager: never copy the `sources` notes for 1.39.10, 1.39.20, 1.39.25 or 1.39.26 into metadata.

Visual (creative director):
11. V1 (must-fix): scene 4 `"move": "shake"` → `"push"` or `"static"` in all five script.json files (§30: locked stage, no handheld jitter in puppet shots).
12. V2 (recommended, strong): `indra_storm` — drop "cloaked figure" (hooded wraith risk); use "a tall rounded column of storm cloud leaning forward like a great looming presence, a smooth rounded featureless top"; use "soft smoky grey-white chalk with darker charcoal shading inside the billows" for contrast.
13. V3 (recommended): scene 11 — drop "where the horse walked before"; "a low plain wooden sacrificial post standing empty with a loose marigold garland lying at its foot".
14. V4 (recommended): scenes 1 and 4 — "a long soft wisp of cloud drifting beside the horse's garland"; check for no rope, bit or bridle.
15. V5 (optional): scenes 2 and 7 — mirror Sagara to stand left facing right so his gesturing arm is the near arm.
16. V6 (optional): scene 3 — add "a grown man" to Anshuman; keep the quiver small.
17. V7 (image and G2 checks): frame 0 reads muted; horse warm ivory, four legs clear, no rearing; scenes 8–9 no diggers, tools, serpents, bodies or red glow; scene 10 lotus below the top third; no stray figures; verse-card conjuncts; rig-qa before render.

## Waiver requests
None.
