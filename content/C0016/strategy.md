# Strategy: C0016 (scriptwriter)

**Decision:** continue in strict narrative order. Open on Sagara's sacrifice and the horse guarded by Anshuman (1.39.4–8) and pay off the Ep13 card ("The Stolen Horse") at once: the hook names the contradiction (the king of gods stole a king's horse), scenes 2–4 tell the sacrifice, the guard and the theft, and the verse card reveals who took it. Tell all of sarga 39 in eleven scenes and stop where the sarga stops: the gods' report to Brahma (1.39.26).
- **Card:** "Next: Brahma's Answer" (hi आगे: ब्रह्मा का उत्तर; gu આગળ: બ્રહ્માનો ઉત્તર; te తర్వాత: బ్రహ్మ సమాధానం; mr पुढे: ब्रह्मदेवांचे उत्तर). It names what opens sarga 40: Brahma replies to the frightened gods (1.40.1). Sarga 40 was read only to label the card; Kapila (1.40.3) is not named.
- **Not narrated:** anything from sarga 40.

**Lint estimates** (all pass; only the advisory hook >2.2 s warning remains, as in Ep10–13):

| Lang | Lint | Owner ceiling | Hook | Card starts | Main loop closes (end of scene 10) |
|---|---|---|---|---|---|
| en | 51.00 s | ≤53 | 2.41 s | 18.5 s | 90% |
| hi | 50.93 s | ≤52 | 2.45 s | 19.3 s | 89% |
| gu | 51.34 s | ≤51.5 | 2.58 s | 19.4 s | 90% |
| te | 50.89 s | ≤52.5 | 2.87 s | 18.5 s | 87% |
| mr | 53.35 s | ≤53.5 | 2.65 s | 19.7 s | 89% |

These are the figures after the story-review fixes (content/C0016/review.md). Before the fixes they were en 51.00, hi 49.30, gu 50.13, te 48.86 and mr 52.36 s.

- At Ep13's render overshoot (renders 52.0–54.3 s at these ceilings), every language should land inside 55 s; every hook is under the 2.9 s aim (te 2.87 s after review F5).
- The payoff line ("the gods went to Brahma") is spoken at about 84–86% of runtime; the end of scene 10 falls at 87–90% (the reviewer accepted it). The gods'-report framing added to scene 11 in hi, gu, te and mr (review F1) moved it inside the guide.
- The lint letter rates are still the 2026-11-16 calibration (mr from one render). `pipeline lint --calibrate` was not run by the scriptwriter; the main session may want to run it before voicing, since Ep10–13 renders now exist.

## Why this shape
- **One theft, one widening wound.** Sarga 39 moves from a sacrifice, to a theft by a god in a borrowed form, to alarm, to a command, to a search that tears the earth, until the gods themselves are afraid. The 55 s eleven-scene shape carries the seven events the owner listed; the 35 s shape would drop the earth's cry or the gods' plea.
- **Turn: the reveal (verse card 1.39.7cd–8ab).** Scene 4 tells what was seen: a rakshasa's shape seized the horse. The card shows the text itself (…वासवः। राक्षसीं तनुमास्थाय यज्ञियाश्वमपाहरत्॥) while the narration says it was no rakshasa: it was Indra himself, in a rakshasa's form. It starts at 18.5–19.7 s, inside A1's 18–25 s window.
- **Main loop:** the king of gods stole a king's horse: how, and what follows? The first beat (how) is answered by the card. The main loop (what the theft sets loose) closes in scene 10: the search grows so fierce that the gods go to Brahma (1.39.23–25). The irony is the text's own: the god's theft ends with the gods afraid.
- **Teaser 1.39.26.** The gods report that Sagara's sons take every creature for the thief, where the sarga ends; the Next card names Brahma's answer.

**Next card alternatives (owner's choice at G1):**
- "Brahma's Answer" (chosen: the first event of sarga 40, 1.40.1; it answers the question the episode ends on).
- "The Gods' Plea" (hi आगे: देवताओं की पुकार; gu આગળ: દેવોની વિનંતી; te తర్వాత: దేవతల మొర; mr पुढे: देवांची विनवणी). Safe, but it names this episode's ending, not the next one's opening.
- "Who Holds Earth?" (hi आगे: धरती का धारक; gu આગળ: ધરતીના ધારક; te తర్వాత: ధరణిని మోసేవాడు; mr पुढे: पृथ्वीचा धारक). The strongest gap (1.40.2–3: the one who holds the earth), but it points toward Kapila, whom the brief keeps out; offered, not recommended.

## Angle and hook
**Contradiction that pays off the card:** the king of gods stole a king's horse (1.39.7–8). It leads on wonder, never on the rakshasa form, the digging or the harm.

| Language | Hook | Spoken |
|---|---|---|
| en | "The king of gods stole a king's horse." | 2.41 s |
| hi | "देवराज ने चुराया एक राजा का घोड़ा।" | 2.45 s |
| gu | "દેવરાજે એક રાજાનો અશ્વ ચોર્યો." | 2.58 s |
| te | "దేవరాజే రాజు అశ్వాన్ని అపహరించాడు." | 2.87 s |
| mr | "देवराजांनी एका राजाचा अश्व चोरला." | 2.65 s |

- **Frame 0:** on the left a fire altar with a tall sacrificial fire; on the right the white horse, large, in side view, walking calmly away, with a tall faceless storm shape beside it and a soft wisp of cloud drifting beside its garland (review V4: no rope, bit or bridle). Muted, it reads as "something took the sacred horse".
- **Every hook carries a finite verb** (gu ચોર્યો, mr चोरला, te అపహరించాడు, the higher register of review F5; mr uses the honorific देवराजांनी, review F8), per the narration-style rule; all are under 2.9 s.
- **"King of gods", not "Indra",** so the verse card still lands as the reveal, and the god is named first in the text's own words.
- **Rejected hooks** (full tables in each `hooks.json`):
  - "Rama's forefather lost his horse to a god" (27/30 en, 26/30 hi). Strong resonance (पूर्वजो मे, 1.39.2), but "lost" is weaker than "stole" and it runs over 3.0 s in gu, te and mr. **G1 fallback** for en and hi.
  - "The earth cried out as sixty thousand princes dug" (23/30). The strongest sound image (1.39.19), but over 3.0 s and it opens on the harm passage.
  - "Indra stole a horse, disguised as a rakshasa" (23/30 en, 20/30 elsewhere). Gives the reveal away, and "disguised" tilts toward mockery of a deity.

## Beats (11 scenes)
| Beat | Scene | Content (locator) |
|---|---|---|
| H1/H2 | 1 | the king of gods stole a king's horse (1.39.7–8); pays off the Ep13 card |
| C | 2 | Rama's forefather Sagara holds his sacrifice between Himavan and the Vindhyas (1.39.2, 4–5) |
| C | 3 | his grandson Anshuman, a great chariot warrior, guards the sacred horse (1.39.6–7) |
| E | 4 | on a holy day of the rite, a rakshasa's shape seizes the horse (1.39.7–8); 0.5 s silence |
| T | 5 | verse card 1.39.7cd–8ab: it was Indra himself, in a rakshasa's form; 0.5 s silence |
| E | 6 | the priests warn that a broken rite brings harm to all (1.39.8–11) |
| E | 7 | Sagara sends his sixty thousand sons to search the sea-girt earth (1.39.11–15, 17) |
| E | 8 | with arms like thunderbolts they dig down to Rasatala (1.39.18, 21); engagement title |
| E | 9 | the earth cries out; cries rise from serpents and beings below (1.39.19–20); 0.4 s silence |
| P | 10 | the troubled gods go to Brahma, for the whole earth is being dug up (1.39.23–25); main loop closes |
| N | 11 | the sons, they said, took every creature for the thief (1.39.26); Next card |

## Silences, loop and engagement
- **Silences:** 0.5 s after scene 4 (before the reveal), 0.5 s after the verse card and 0.4 s after scene 9 (before the payoff).
- **Loop type:** composition. Scene 11 reuses frame 0's framing at night: the fire altar on the left; on the right, where the horse walked away, an empty wooden post with the marigold garland fallen at its foot, and far behind, the torn earth running to the horizon with a few tiny golden lights.
- **Engagement (A4):** the title card on scene 8 (the wonder beat: they dug down to Rasatala) reads "Which god stole the horse?". The answer, Indra, is in scene 5 (1.39.7–8). It is a share question with a real answer, placed after the reveal and before the solemn scene 9.
  - hi: घोड़ा किस देवता ने चुराया?
  - gu: અશ્વ કયા દેવે ચોર્યો?
  - te: అశ్వాన్ని దొంగిలించిన దేవుడెవరు?
  - mr: अश्व कोणत्या देवाने चोरला?
  - **Alternative (owner's choice):** "How deep did they dig?" (answer: down to Rasatala, scene 8; hi कितना गहरा खोदा उन्होंने?; gu કેટલે ઊંડે ખોદ્યું?; te ఎంత లోతు తవ్వారు?; mr किती खोल खणले?). It keeps comments off the god-as-thief angle entirely; it is a weaker share prompt.
  - **Suggested pinned comment:** "Which god stole Sagara's horse, and in what form? (Valmiki Ramayana 1.39.7–8)"

## Sensitivity plan (for the owner at G1)
Sarga 39 has three delicate passages: a god carries off the horse in a rakshasa's form (1.39.7–8); the earth, split by spears and ploughs, cries out, and the nagas, asuras, rakshasas and beings cry out as they are struck (1.39.19–20); the gods report that the water-dwellers are struck and that the sons harm all beings (1.39.25–26). The plan below governs the narration in every language, every title and caption, the visuals and the creative director's prompts. It was written before any narration.

1. **Indra as the thief, in a rakshasa's form (1.39.7–8).**
   - **Narration:** the text's own words, with dignity and no mockery. Scene 4 tells what was seen ("a rakshasa's shape seized the horse"; hi राक्षस-सी आकृति, gu રાક્ષસ જેવી આકૃતિ, mr राक्षसासारखी आकृती, so it is never heard as "demoness", review F3); scene 5, over the verse card, names him: "It was no rakshasa: it was Indra himself, in a rakshasa's form" (hi वह राक्षस नहीं, राक्षस-रूप में स्वयं इंद्र थे; gu એ રાક્ષસ નહોતો, રાક્ષસરૂપે સ્વયં ઇન્દ્ર હતા; te అది రాక్షసుడు కాదు, రాక్షస రూపంలో ఇంద్రుడే; mr तो राक्षस नव्हता, राक्षसरूपात स्वतः इंद्र होते). Indra keeps the honorific in hi, gu and mr. The hook calls him "the king of gods" and uses "stole", the text's sense (अपाहरत्, 1.39.8; हर्तारम्, 1.39.10; यज्ञहरः, 1.39.26). No words like "disguise", "trick", "sneaky" or "villain", and no motive (sarga 39 gives none; the later "hundredth sacrifice" rivalry is not used). Indra is never named in a title, the thumbnail or the Next card; the engagement title asks "which god", and its answer is spoken only in scene 5.
   - **Visual:** `indra_storm` (new, revised per review V2): a tall rounded column of storm cloud leaning forward like a great looming presence, a smooth rounded featureless top, soft smoky grey-white chalk with darker charcoal shading inside the billows, thin threads of golden lightning inside, its lower edge trailing like smoke. A soft wisp of cloud drifts beside the horse's garland (V4). Never a face, fangs, horns, claws, limbs, weapons, blood or a monstrous rakshasa, and never a figure of Indra himself. Scenes 1 and 4 only; `divine` accent, so the threads are gold.
   - **Options for the owner:**
     - **A (chosen):** scene 4 "a rakshasa's shape", scene 5 names Indra over the verse card.
     - **B (gentler):** scene 5 "It was a god himself, in a rakshasa's form" (Indra is named only in the Sanskrit on the card, वासवः). Less specific; the engagement answer becomes "Indra (Vasava)" in the pinned comment.
     - **C (hook):** "Rama's forefather lost his horse to a god" (en 2.74 s, hi 2.94 s; over 3.0 s in gu, te and mr, which would keep hook 1).
2. **The digging and the harm to beings (1.39.18–26).**
   - **Narration:** with restraint. "With arms like thunderbolts, they dug the earth down to Rasatala" (1.39.18, 21) is told as wonder. "The earth cried out, and cries rose from serpents and beings below" (1.39.19–20). "Troubled, the gods went to Brahma, for the whole earth was being dug up" (1.39.23–25a). "Sagara's sons, they said, took every creature for the thief" (1.39.26), told as the gods' report in every language (hi देवताओं ने कहा; gu દેવોએ કહ્યું; te దేవతలు చెప్పారు; mr देव म्हणाले की; review F1).
   - **Not rendered in any language:** the spears, thunderbolt-like weapons and ploughs (1.39.19); वध्यमानानाम् ("as they were struck", 1.39.20); वध्यन्ते जलचारिणः ("the water-dwellers are struck", 1.39.25b); हिंसन्ति ("they harm", 1.39.26b); the priests' order to kill the thief (हर्तारं जहि, 1.39.10). No word for killing, slaying, blood or death in any line, title or caption.
   - **Visual:** landscape only. Scene 8: `dug_earth` (new), long trenches of turned warm brown earth seen from high above, one great stepped shaft dropping into darkness with a faint golden glow far below, small golden lights (the sons) along the rims. Scene 9: a dark cracked landscape, dust rising from the cracks, small trembling points of amber light deep inside; no serpents, no bodies, no figures, no tools. Melody "grief", wind bed only.
   - **Options for the owner:**
     - **A (chosen):** as above.
     - **B (gentler):** scene 9 "The earth cried out, and the beings of the deep were troubled" (drops the serpents; a softer word for the cry). Saves about 0.3 s in en.
     - **C (more explicit, not recommended):** "…and serpents and beings below were slain" (true to 1.39.20, but it puts a killing into a Short).
     - **D:** scene 11 "…and harmed every creature, crying 'thief!'" (closer to हिंसन्ति; needs `quote_src` VR 1.39.26); not recommended.
3. **The horse.** `yajna_ashva` (new): a dignified white sacrificial horse with a warm ivory coat (no silver or cool white), in clean side view with its four legs clear and apart, a saffron cloth with a gold border and a marigold garland. It is led, never dragged, and never shown with a rope, bit or bridle (review V4): in scenes 1 and 4 it walks or stands calm with its head high; it is never rearing, struck, bound by the legs, fallen or hurt. In the rig only the head and tail move; the hooves stay pinned. Scene 11 shows only the empty post and the fallen garland; its prompt no longer mentions the horse (review V3).
4. **The sixty thousand sons.** Never a crowd of faces. They appear only as `sagara_sons_lights` (reused from Ep13): a stream of small golden lights pouring out across the plain from Sagara's pointing hand (scene 7) and scattered lights along the rims of the trenches (scenes 8 and 11). No diggers, no tools, no figures in the landscapes.
5. **Hook and scope.**
   - **The hook leads on wonder and contradiction** (the king of gods stole a king's horse), never on the rakshasa form, the digging or the harm.
   - **Other figures:** Sagara (`sagara`, reused) in scenes 2, 6 and 7 (in scenes 2 and 7 he stands on the left facing right, so his gesturing right arm is the near arm, review V5); Anshuman (`anshuman`, new) as a grown man with a short beard and a small quiver, so he never reads as a boy (the Ep13 G2 lesson; review V6); one priest (`yajna_priest`, new) for the priests; Brahma as `brahma_light` and the gods as `devas_light` (reused). Faces are drawn only on human figures; deities are featureless symbols.
   - **Accent and palette:** `divine` for the storm shape and Brahma (scenes 1, 4, 10); `ayodhya` for the sacrifice, the king, the land and the trenches (2, 3, 6, 7, 8, 9, 11). Warm gold, saffron, ochre and earth tones; no "silver" or cool blues in any new token or prompt, because the palette drifts them green.
   - **Composition:** 1–2 large figures per scene, side or three-quarter, limbs clear, open board around heads; no stray walkers or crowds in landscapes; no jewellery on the priest; Anshuman's circlet and Sagara's crown are their only gold.
   - **No later traditions:** no Kapila, no ashes, no motive for Indra's theft, no ashvamedha count, no naming of the sea after the sons. Sarga 40 is read only for the card label.
   - **Seeds:** 16006, 16008, 16009, 16010 unchanged; scenes whose visual changed after review take the 161xx pattern: 16101, 16102, 16103, 16104, 16107, 16111 (16005 unused: the verse card).

## Engine v3 (chalk puppets)
- **Composition.** 1–2 figures per scene, large, in side or three-quarter view, arms held a little away from the body, open board around every head, crown, flame and light. Peaks, the storm's top and the lotus stay below the top third.
- **New tokens** (added to `profiles/characters/ramayana.json`): `yajna_ashva`, `indra_storm`, `anshuman`, `yajna_priest`, `dug_earth`. Reused: `sagara`, `sagara_sons_lights`, `brahma_light`, `devas_light`. The creative director may refine them.
- **Rig notes.** The per-scene puppet direction is in each `script.md`. Heads ≤3°, forearms ≤6° at the elbow (Sagara's raised hand and pointing arm, the priest's raised forearms), standing feet and hooves pinned, no walk cycles. The stage is locked in every puppet shot (scene 4 `move` is now `static`, review V1: no camera shake). The storm drifts and leans as an element; its golden threads flash once on "seized". The sons' lights twinkle outward in waves; the shaft's glow swells; the amber points tremble; the gods' orbs rise toward the lotus (translation only).

## Applied learnings (data/reports/latest_insights.json, 2026-11-25T09:55:45+0530)
- **A1** (anecdote, n=36): applied. The stake is in the first line, and the verse card turn starts at 18.5–19.7 s, inside the 18–25 s window. The eleven-scene shape is kept because the owner listed seven events.
- **A2** (anecdote, n=1): applied. Hooks are 2.41–2.87 s, natively short, each with a verb.
- **A3** (anecdote, n=36): partly applied. 50.9–53.4 s by lint, below every owner ceiling (en 2.0 s, hi 1.1 s, gu 0.2 s, te 1.6 s, mr 0.2 s under), but not in the lower half of 35–55 s, which would drop the payoff.
- **A4** (anecdote, n=36): applied on screen. The share prompt on scene 8 is "Which god stole the horse?", answered in scene 5.

## Recommended G1 choices (review F10; confirmed by the coordinator)
The reviewer and the coordinator recommend these four choices; the owner confirms or changes them at G1:
- **Indra: option A** (scene 4 "a rakshasa's shape", scene 5 names Indra over the verse card).
- **Digging and harm: option A** (the earth cried out; cries rose from serpents and beings below; no killing words; landscape only).
- **Next card: "Brahma's Answer"** (1.40.1).
- **Engagement line on scene 8** ("Which god stole the horse?").

## Risks and checks
- **Hindi speech rate:** lines keep at most two commas (scenes 3 and 9 have two).
- **mr rate:** calibrated from one render.
- **Unreviewed languages:** gu, te and mr are `unreviewed-language`. Native checks owed: the hooks (દેવરાજે, దేవరాజే… అపహరించాడు, देवराजांनी), the cry words (કણસી ઊઠી, ఆక్రోశించింది, आक्रंदली), the broken-rite words (ખંડિત, భంగమైతే, भंगला), te యాగాశ్వాన్ని రక్షించాడు, mr रक्षण करी (literary habitual past, used to hold the ceiling), and the mr agreement in scene 5 (तो राक्षस नव्हता… इंद्र होते).
- **en TTS:** "Suggura" (approved in Ep13), "raakshusa", "Rusaatulaa", "Unshumaan", "Vindhyaas"; check the transcripts at G2.
- **Image risks:**
  - Scenes 1 and 4: the storm may grow a face, eyes, horns or claws, or turn into a Western demon; regenerate with the token unchanged (positive phrasing only). The horse may rear or show a bridle and bit; regenerate.
  - Scene 3: Anshuman must read as a grown man (short beard); the bow stays clear of the body.
  - Scenes 8 and 9: no diggers, tools, serpents, bodies or red tones; if the cracks glow red, regenerate (warm amber only).
  - Scene 10: the lotus must stay below the top third.
  - Scene 11: the post must be empty, the garland on the ground; no horse, no figure.

## Story-review fixes applied (content/C0016/review.md, 2026-11-25)
- **Must-fix:** V1, scene 4 `move` `shake` → `static` in all five script.json files (locked stage in puppet shots, §30).
- **Recommended:**
  - F1: scene 11 in hi, gu, te and mr is now the gods' report (hi देवताओं ने कहा, सगर के पुत्र हर प्राणी को चोर समझ रहे हैं। · gu દેવોએ કહ્યું, સગરપુત્રો દરેક જીવને ચોર માને છે. · te సగర పుత్రులు ప్రతి జీవినీ దొంగగానే భావిస్తున్నారని దేవతలు చెప్పారు. · mr देव म्हणाले की सगरपुत्र प्रत्येक जीवालाच चोर समजतात.).
  - F2: scene 10 gives the cause first in hi (सारी धरती खुदती देख…), gu (આખી ધરતી ખોદાતી જોઈ…) and mr (पृथ्वी खणलेली पाहून…, shortened from the reviewer's सारी पृथ्वी खणली जाताना पाहून to hold the 53.5 s ceiling).
  - F3: scene 4 राक्षस-सी आकृति (hi), રાક્ષસ જેવી આકૃતિ (gu), राक्षसासारखी आकृती (mr).
  - F5: te hook దేవరాజే రాజు అశ్వాన్ని అపహరించాడు. (2.87 s) and the scene 8 card అశ్వాన్ని అపహరించిన దేవుడెవరు?; hooks.json updated.
  - F6: te scene 9 నాగుల, జీవుల ఆర్తనాదం; te scene 3 యాగాశ్వాన్ని రక్షించాడు.
  - V2: `indra_storm` token rewritten (no "cloaked figure"; smoky grey-white with charcoal shading). V3: scene 11 prompt no longer mentions the horse. V4: scenes 1 and 4 "a long soft wisp of cloud drifting beside the horse's garland".
- **Optional, applied:**
  - F4: hi scene 3 सगर के पौत्र अंशुमान.
  - F7 (partly): mr scene 6 reported speech (पुरोहित म्हणाले की…), mr scene 9 नागांचा आणि जीवांचा. mr scene 2 सगर यांनी was tried and reverted to सगरांनी: with all fixes mr reached 55.17 s, over its 53.5 s ceiling.
  - F8: mr hook देवराजांनी (honorific); gu scene 3 રક્ષા કરતો હતો.
  - V5: Sagara stands on the left facing right in scenes 2 and 7, so his gesturing right arm is the near arm; the stream of lights in scene 7 now flows to the right.
  - V6: Anshuman is "a grown man" with a small quiver (scene 3 and the token).
- **Trims to hold the mr ceiling:** scene 3 करत होता → करी; scene 10 shortened as above; scene 11 समजत आहेत → समजतात; scene 6 म्हणाले की instead of सांगितले की.
- **Learnings blocks:** the hi, gu, te and mr `learnings` now describe that language's own hook, trims and engagement line instead of copying the en wording.
- **New seeds:** 16101 (scene 1), 16102 (2), 16103 (3), 16104 (4), 16107 (7), 16111 (11).
- **Not applied (not the scriptwriter's):** F9 (G2 transcript check), F10 packager note (keep the `sources` notes for 1.39.10, 20, 25, 26 out of metadata), V7 (image and G2 checks).
