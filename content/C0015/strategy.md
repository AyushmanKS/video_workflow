# Strategy: C0015 (scriptwriter)

**Decision:** continue in strict narrative order. Open on Sagara's longing (1.38.2) and pay off the Ep12 card ("The Childless King") twice: the hook names the contradiction (a childless king, sixty thousand sons), and scene 2 tells his longing. Tell all of sarga 38 in eleven scenes and stop where the sarga stops: Sagara resolves to sacrifice (1.38.24).
- **Card:** "Next: The Stolen Horse" (hi आगे: यज्ञ-अश्व की चोरी; gu આગળ: યજ્ઞના અશ્વની ચોરી; te తర్వాత: యాగాశ్వ అపహరణ; mr पुढे: यज्ञाश्वाची चोरी). It names what opens the action of sarga 39: Indra, in a rakshasa form, carries off the sacrificial horse that Anshuman guards (1.39.6–8). Sarga 39 was read only to label the card.
- **Not narrated:** anything from sarga 39.

**Lint estimates** (all pass; only the advisory hook >2.2 s warning remains, as in Ep10–12):

| Lang | Lint | Owner ceiling | Hook | Card starts | Gourd beat closes | Exile closes |
|---|---|---|---|---|---|---|
| en | 52.83 s | ≤53 | 2.82 s | 17.5 s | 70% | 89% |
| hi | 51.91 s | ≤52 | 2.78 s | 18.5 s | 70% | 89% |
| gu | 51.34 s | ≤51.5 | 2.93 s | 18.0 s | 71% | 90% |
| te | 52.24 s | ≤52.5 | 2.87 s | 18.2 s | 71% | 89% |
| mr | 53.35 s | ≤53.5 | 2.98 s | 18.5 s | 72% | 90% |

These are the figures after the story-review fixes (content/C0015/review.md). Before the fixes they were en 52.83, hi 51.91, gu 51.17, te 52.40 and mr 53.19 s.

- The ceilings follow the brief's calibration note: in Ep12 gu rendered 3.3 s and te 2.75 s over their lint estimates (55.27 / 56.07 s). At the same overshoot this episode would render near gu 54.5 s and te 55.2 s, inside the 60 s hard limit; te could graze 55 s (QA warns only).
- The lint letter rates are still the 2026-11-16 calibration (mr from one render). `pipeline lint --calibrate` was not run by the scriptwriter; the main session may want to run it before voicing, since Ep10–12 renders now exist.

## Why this shape
- **Two arcs in one sarga.** Sarga 38 moves from longing (a righteous king without a child), to tapas, to a boon, to a choice, to wonder (the gourd and the jars), and then turns: the one son of the line is cruel, and the father banishes him for his people. The 55 s two-beat shape (T1, E2, P) carries both; the 35 s shape would drop the exile, which the owner listed and which explains why Anshuman, not Asamanja, carries the story into sargas 39–41.
- **Turn: the choice (verse card 1.38.12).** "One son to carry the line, or many, mighty, famed and full of zeal: which of you wants which boon?" The boon becomes a choice. The verse carries no sensitive wording, which is why it was chosen over 1.38.8 (जनयिष्यति) or 1.38.17 (गर्भतुम्बम्). It starts at 17.5–18.5 s, at or just before the opening of A1's 18–25 s window.
- **Main loop:** how does a childless king come to have sixty thousand sons? It closes in scenes 7–8 (from a gourd, sixty thousand sons, tended in jars until they grew, 1.38.16–19) at about 70% of runtime. **Second beat:** the one son chosen to carry the line turns cruel; it closes in scene 10 (Sagara banishes his own son, 1.38.22) at 89–90% by lint, the late edge of the 85–90% guide.
- **Teaser 1.38.22–24.** Anshuman is loved by all, and Sagara resolves on a sacrifice, where the sarga ends; the Next card names the stolen horse.

**Next card alternatives (owner's choice at G1):**
- "The Stolen Horse" (chosen: a concrete object and a theft, the first event of sarga 39 that moves the story; Indra is not named on the card).
- "Sagara's Sacrifice" (hi आगे: सगर का यज्ञ; gu આગળ: સગરનો યજ્ઞ; te తర్వాత: సగరుని యాగం; mr पुढे: सगरांचा यज्ञ). Safest and closest to 1.38.24, but it repeats this episode's last line.
- "Indra's Theft" (hi आगे: इंद्र की चोरी; gu આગળ: ઇન્દ્રની ચોરી; te తర్వాత: ఇంద్రుని చౌర్యం; mr पुढे: इंद्राची चोरी). Strongest gap, but it gives the twist away and puts a god in the role of thief on a title card; offered, not recommended.

## Angle and hook
**Contradiction that pays off the card:** a childless king won sixty thousand sons (1.38.2, 6–8, 14, 17–19). It leads on wonder, never on the gourd's origin and never on Asamanja's cruelty.

| Language | Hook | Spoken |
|---|---|---|
| en | "A childless king won sixty thousand sons." | 2.82 s |
| hi | "निःसंतान राजा को मिले साठ हज़ार पुत्र।" | 2.78 s |
| gu | "નિઃસંતાન રાજાને સાઠ હજાર પુત્રો થયા." | 2.93 s |
| te | "సంతానం లేని రాజుకు అరవై వేల కొడుకులు." | 2.87 s |
| mr | "निपुत्रिक राजाला साठ हजार पुत्र झाले." | 2.98 s |

- **Frame 0:** Sagara standing large on his palace terrace in the lower right, looking out over a dark plain where countless small golden lights spread to the horizon. Muted, it reads as "one king, a multitude".
- **gu and mr hooks carry a verb** after review F3 (gu પુત્રો થયા, mr पुत्र झाले), per the narration-style rule. Both stay under the 3.0 s hard limit, but **mr is 2.98 s and gu 2.93 s**, the tightest hooks in the series. **For G1:** if either renders over 3.0 s, the fallback is the earlier verbless form (gu નિઃસંતાન રાજાને સાઠ હજાર પુત્રો. 2.58 s; mr निपुत्रिक राजाला साठ हजार पुत्र. 2.65 s), which is a full dative sentence in both languages. **te** keeps its verbless dative form (రాజుకు… కొడుకులు, standard Telugu; with a verb it would pass 3.0 s). Native confirmation owed (unreviewed-language).
- **Rejected hooks** (full tables in each `hooks.json`):
  - "Sixty thousand sons came from one gourd" (27/30). The strongest image, but it opens on the most delicate detail and can read as comic out of context.
  - "Rama's forefather had sixty thousand and one sons" (25/30). Over 3.0 s in every language, and "forefather" comes from 1.39.2, outside the episode.
  - "One son, or sixty thousand: which would you choose?" (21–24/30). Over 3.0 s in en and mr; better as the pinned comment.

## Beats (11 scenes)
| Beat | Scene | Content (locator) |
|---|---|---|
| H1/H2 | 1 | a childless king won sixty thousand sons (1.38.2, 8, 17–19) |
| C | 2 | Sagara of Ayodhya, righteous, longed for a child (1.38.2); pays off the Ep12 card |
| C/E1 | 3 | with Keshini and Sumati he does tapas on Himavan (1.38.3–5) |
| E1 | 4 | after a hundred years Bhrigu promises one queen a son, the other sixty thousand (1.38.6–8); 0.5 s silence |
| T | 5 | verse card 1.38.12: the queens ask whose is whose; the sage lets them choose (1.38.9–12); 0.5 s silence |
| E2 | 6 | Keshini chooses the one son to carry the line; Sumati sixty thousand (1.38.13–14) |
| P1 | 7 | Keshini's son Asamanja; from a gourd, sixty thousand sons (1.38.16–17) |
| P1 | 8 | nurses tend them in jars of ghee until they grow into handsome youths (1.38.18–19); main loop closes; engagement title |
| E2 | 9 | Asamanja is cruel to the city's children, a torment to the good (1.38.20–21); 0.4 s silence |
| P | 10 | Sagara banishes his own son for his people's sake (1.38.22); second beat closes |
| N | 11 | Anshuman is loved by all; Sagara resolves on a sacrifice (1.38.22–24) |

## Silences, loop and engagement
- **Silences:** 0.5 s after scene 4, 0.5 s after the verse card and 0.4 s after scene 9 (before the exile).
- **Loop type:** composition. Scene 11 reuses frame 0's framing at first light: Sagara large in the lower-right foreground on the terrace; on the left, where the sea of lights glowed, a square red-brick fire altar with a tall sacrificial fire.
- **Engagement (A4):** the title card on scene 8 reads "Which queen chose sixty thousand?". The answer, Sumati, is in scene 6 (1.38.14). It is a safe wonder question that keeps replies away from scene 9.
  - hi: साठ हज़ार पुत्र किस रानी ने चुने?
  - gu: સાઠ હજાર પુત્રો કઈ રાણીએ માગ્યા?
  - te: అరవై వేలను కోరిన రాణి ఎవరు?
  - mr: साठ हजार पुत्र कोणत्या राणीने निवडले?
  - **Placement option:** Ep12 put the share prompt on the payoff scene. Here the payoff (scene 10, the exile) is solemn, so the prompt sits on the wonder beat (scene 8). The owner can move it to scene 10 or scene 11 (then the Next card moves to the pinned comment); no timing changes.
  - **Suggested pinned comment:** "Which queen chose sixty thousand sons? Bonus: Sumati was the sister of Garuda (1.38.4)."

## Extended sensitivity plan (for the owner at G1)
Sarga 38 has two delicate passages: the sixty thousand sons from a gourd, raised in jars of ghee (1.38.17–18), and Asamanja throwing the city's children into the Sarayu and laughing as they sink (1.38.20–21). The plan below governs the narration in every language, every title and caption, the visuals and the creative director's prompts. It was written before any narration.

1. **The gourd and the jars (1.38.16–19).**
   - **Narration:** only as wonder. "In time came Keshini's son, Asamanja; and from a gourd, sixty thousand sons" (hi एक तुंबी से निकले; gu તુંબડામાંથી નીકળ્યા; te తుంబ నుంచి… వచ్చారు; mr तुंब्यातून… आले). "Nurses tended them in jars of ghee, till all grew into handsome youths" (1.38.18–19).
   - **Not rendered in any language:** गर्भ / गर्भतुम्बम्, the birth verb व्यजायत (1.38.16–17), the splitting of the gourd, and any womb, pregnancy, labour, delivery or "bore/gave birth" wording. Keshini's son is "Keshini's son" (केशिनी का पुत्र था), not "born to". The boon's begetting verbs (जनयिता, जनयिष्यति, 1.38.8, 10) are "promised one queen a son" and "whose was whose".
   - **Visual:** scene 7 is objects and light: one tall lamp with a single steady flame on the left (the one son) and, in the centre, `tumba_light`, a round dried gourd of warm golden light standing upright on a stone pedestal, like a tanpura gourd (review V1, must-fix; the long bottle gourd on its side is gone), with a stream of `sagara_sons_lights` rising from its top like sparks. Scene 8 is `ghrita_jars` in a long empty pillared hall (review V7), each jar with a small golden glow at its mouth, the glows brightening row by row. In the rig the gourd and the glows change brightness only, never scale. No woman, no body, no infant is drawn in either scene, and no infant is ever drawn in or near a jar.
   - **Options for the owner:**
     - **A (chosen):** keep "jars of ghee" (घृतपूर्णेषु कुम्भेषु, specific and true).
     - **B:** "tended in jars until they grew" (the brief's wording, drops "ghee"; saves about 0.3 s in en).
     - **C:** drop the jars entirely ("nurses tended them till they grew"); scene 8's visual would then need a new still (rows of small lamps).
2. **Asamanja's cruelty (1.38.20–21).** It is narrated, because it explains the exile (1.38.22) and why the line passes to Anshuman. It is narrated with restraint, and nothing of it is drawn.
   - **Option A (chosen):** "But Asamanja grew cruel to the city's children, a torment to the good" (hi नगर के बच्चों पर क्रूर था, सज्जनों को सताता था; gu નગરનાં બાળકો પર ક્રૂર હતો, સજ્જનોને સતાવતો; te నగర పిల్లల పట్ల క్રూరుడు, సజ్జనులను బాధించేవాడు; mr नगरातील मुलांशी क्रूर वागे, सज्जनांना छळे). It names the victims the text names, without the river, the throwing, the sinking or the laughter. "A torment to the good" (सज्जनप्रतिबाधकः) widens it so the line does not dwell on children.
   - **Option B (gentler):** "But Asamanja grew cruel to the people of the city" (पौराणामहिते युक्तः, 1.38.22). It drops the children altogether and is still true. Saves about 0.4 s in en.
   - **Option C (more explicit, not recommended):** "…cruel to the city's children, casting them into the Sarayu." True to 1.38.20 but brings a drowning image into a Short; rejected.
   - **Option D:** omit the cause ("Sagara banished his own son, Asamanja, from the city"). It loses the reason and makes the father seem harsh; not recommended.
   - **Visual (scene 9):** the closed carved gate of Ayodhya and the empty dusty road leading to it under a warm amber dusk sky, landscape and architecture only (review V5: no river, so nothing visual links to the drowning). No figure, no child. Melody "grief", wind bed only, no one-shot sound.
   - **Titles and thumbnails:** no title card on scene 9; Asamanja is never named in a title, thumbnail or Next card.
3. **The exile (1.38.22).** "So Sagara, for his people's sake, banished his own son from the city." The king acts with grave dignity and for the citizens, which is the reason the text gives.
   - **Visual (scene 10):** Sagara standing in the open gateway, calm and grave, his right hand raised a little, palm open, as if letting go; Asamanja (`asamanja_back`) small and far down the road, seen only from behind, with no face, weapon or water. Neither figure is drawn in anger.
4. **The queens (1.38.3–4, 9–14).** Modest, unadorned, never sensual. New tokens `keshini` and `sumati`, built on the Uma and Mena rules: plain full-length cotton saris with the end drawn over the head and falling behind the shoulders so the raised forearm stays free (review V6), single braid, ears, wrists and forehead plain, exactly two arms; told apart by colour (Keshini cream with a saffron border, Sumati pale ochre with a deep red border). Sumati is a human queen with no bird features for her kinship with Suparna. They appear only in scene 6, each lifting an open palm beneath her light (one golden light; a cloud of tiny lights), the lights floating above and in front of the hand, never against the body; they are never drawn with infants, the gourd or the jars, and never as mother figures.
   - **Bhrigu (`bhrigu`, new):** a human sage with a face, tall and lean, long white beard ending above the chest, white topknot, three ash lines, sacred thread, dark ochre dhoti; standing in three-quarter view with his right hand raised in blessing, clear of the beard against open board (scene 4). Sagara sits cross-legged before him with head bowed (review V3: no kneeling template), and the single light floats on the left, the cloud of lights on the right, matching scenes 6–7 (review V2).
   - **Sagara (`sagara`, new):** black chin-length beard, long hair, tall simple gold crown, saffron dhoti, cream shawl on one shoulder; distinct from Dasharatha and Kushanabha. 1–2 figures per scene throughout (scene 3 shows Sagara alone in tapas; the queens are named, not drawn there).
5. **Hook and scope.**
   - **The hook leads on wonder and contradiction** (a childless king, sixty thousand sons), never on the gourd's origin, the jars or the cruelty.
   - **Accent and palette:** `ayodhya` for the city scenes (1, 2, 9, 10, 11), `divine` for the tapas, the boon, the choice, the gourd and the jars (3, 4, 6, 7, 8). Warm gold, saffron and earth tones; no "silver-white" or cool blues in any new token or prompt, because the palette drifts them green.
   - **No Puranic additions:** no Aurva, no Sagara-born-with-poison story, no Haihaya wars, no Asamanja-as-yogi reading, no Kapila or ashes (those belong to sargas 39–40 and are not anticipated).
   - **Seeds:** 15001, 15002, 15011 unchanged; scenes whose visual changed after review take the 151xx pattern: 15103, 15104, 15106, 15107, 15108, 15109, 15110.

## Engine v3 (chalk puppets)
- **Composition.** 1–2 figures per scene, large, in side or three-quarter view, arms held a little away from the body, open board around every head, crown, flame and light. Peaks, towers and the gateway stay below the top third.
- **New tokens** (added to `profiles/characters/ramayana.json`): `sagara`, `keshini`, `sumati`, `bhrigu`, `asamanja_back`, `sagara_sons_lights`, `tumba_light`, `ghrita_jars`. The creative director may refine them.
- **Rig notes.** The per-scene puppet direction is in each `script.md`. Heads ≤3°, forearms ≤6° at the elbow (Bhrigu's blessing, the queens' open palms, Sagara's letting-go gesture), standing feet and seated legs pinned; the far figure in scene 10 only translates along the road. Lights carry the wonder: the sea of lights twinkles in waves, the gourd's glow swells and its sparks rise, the jar glows brighten row by row.

## Applied learnings (data/reports/latest_insights.json, 2026-11-24T22:41:17+0530)
- **A1** (anecdote, n=31): applied. The stake is in the first line. The episode uses the 55 s two-beat shape, and the card comes at 17.5–18.5 s, at or just before the opening of the 18–25 s window.
- **A2** (anecdote, n=1): applied. Hooks are 2.78–2.98 s, natively short (gu and mr now carry a verb, review F3).
- **A3** (anecdote, n=31): partly applied. The density needs the two-beat shape, so the episode was cut to the owner's per-language ceilings instead of the lower half.
- **A4** (anecdote, n=31): applied on screen. The share prompt on scene 8 is "Which queen chose sixty thousand?", answered in scene 6.

## Recommended G1 choices (review F11)
The reviewer and the coordinator recommend these four choices; the owner confirms or changes them at G1:
- **Jars: option A**, keep "jars of ghee" (घृतपूर्णेषु कुम्भेषु, 1.38.18).
- **Asamanja: option A**, "cruel to the city's children, a torment to the good", narrated with restraint; scene 9 draws only the closed gate and the empty road.
- **Next card: "The Stolen Horse"** (1.39.6–8).
- **Engagement line on scene 8** ("Which queen chose sixty thousand?"), the last wonder beat before the solemn exile.

## Story-review fixes applied (content/C0015/review.md, 2026-11-24)
- **Must-fix:** V1, `tumba_light` is now a round dried gourd with a short curved stem, like a tanpura gourd, standing upright in warm golden light, with a round halo and a stream of light rising from its top; scene 7's visual and rig follow it (brightness only, never scale). New seed 15107.
- **Recommended:**
  - F1: en `tts` "Suggura" (scenes 2, 10, 11); check the transcripts at G2.
  - F2: gu ધાત્રીઓએ, mr धात्रींनी (nurse, not the midwife sense). Native check owed.
  - F3: gu hook પુત્રો થયા (2.93 s), mr hook पुत्र झाले (2.98 s); both ≤3.0 s; verbless fallback recorded above for G1.
- **Optional, applied:**
  - F4: gu scene 10 નગરમાંથી કાઢ્યો (पुरात्), not દેશવટો.
  - F5: scene 5 is reported speech in hi (ऋषि ने चुनाव उन्हीं पर छोड़ा), gu (ઋષિએ પસંદગી તેમને સોંપી), te (ఎంపిక వారికే వదిలారు ముని), mr (ऋषींनी निवड त्यांच्यावर सोपवली).
  - F6: hi scene 8 हो गए.
  - F7: scene 7 keyword highlight is on the number (sixty / साठ / સાઠ / అరవై / साठ), not the gourd word.
  - F8: scene 4 `quote_src` is VR 1.38.8 (vulgate).
  - F9: te was 52.57 s after the fixes, above its 52.5 s ceiling, so scene 9 drops కానీ (52.24 s).
  - V2: scene 4 single light on the left, cloud on the right. V3: Sagara seated cross-legged in scene 4. New seed 15104.
  - V4: warm palette words in scenes 3 (warm golden evening light, pale golden snow), 9 (warm amber dusk) and 10 (warm early dawn); `asamanja_back` wears a dark brown shawl. New seeds 15103, 15110.
  - V5: scene 9 is the closed city gate and the empty road, no river; sfx `wind`. New seed 15109.
  - V6: `keshini` and `sumati` tokens: the sari end falls behind the shoulders, forearms free; in scene 6 the lights float above and in front of each hand. New seed 15106.
  - V7: scene 8 is "a long empty pillared hall". New seed 15108.
- **Trims to hold the ceilings after F2–F6:** hi drops तो (scene 5), तब (scene 10) and और (scene 7); gu drops ત્યારે and shortens કાઢી મૂક્યો to કાઢ્યો (scene 10); mr drops तेव्हा (scenes 5 and 10), च (scene 5) and होते (scene 2); te drops కానీ (F9).
- **Not applied (not the scriptwriter's):** F10 (metadata, packager), V8 (image and G2 checks, creative director and reviewer).

## Risks and checks
- **Hindi speech rate:** lines keep at most two commas (scenes 4 and 5 have two).
- **mr rate:** calibrated from one render.
- **Unreviewed languages:** gu, te and mr are `unreviewed-language`. Native checks owed: the gourd word (gu તુંબડું, te తుంబ, mr तुंबा), the gu/mr hook verbs (F3) and the te verbless hook, ધાત્રી/धात्री (F2), and te క్రూరుడు / mr छळे register.
- **Image risks:** scene 7 may draw a realistic gourd vegetable or a basket; regenerate with the token unchanged. Scene 8 must show jars and glows only; if the model puts babies in the jars, regenerate with the token unchanged (positive phrasing only; no negatives). Scene 6 queens: check for jewellery drift (the Uma lesson) and arms clear of the sari. Scene 10: Asamanja must stay small and from behind.
- **te duration:** at Ep12's overshoot (+2.75 s) te would render about 55.2 s, a QA warning only.
