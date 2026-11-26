# Strategy: C0017 (scriptwriter)

**Decision:** keep to strict narrative order. Pay off the Ep14 card ("Brahma's Answer") at once: the hook names the contradiction (the earth's keeper was called a thief), scene 2 and the verse card give Brahma's answer (1.40.1–3), and the rest of the episode plays out the foretold fire. All of sarga 40 is told in eleven scenes, stopping where the sarga stops: the heaps of ash (1.40.30).
- **Card:** "Next: Anshuman's Search" (hi आगे: अंशुमान की खोज; gu આગળ: અંશુમાનની શોધ; te తర్వాత: అంశుమంతుని అన్వేషణ; mr पुढे: अंशुमानचा शोध). It names what opens sarga 41: Sagara sends his grandson Anshuman after his sons (1.41.1–5). Sarga 41 was read only for the label.
- **Owner instruction (2026-11-26, relayed by the coordinator):** no sensitivity softening; narrate and depict sarga 40 as the text says. It replaces the brief's sensitivity plan. The production rules (duration, hooks, citations, no later traditions, puppet composition, palette, Hindi commas) still apply.

**Lint estimates after the story-review fixes** (all pass; only the advisory hook >2.2 s warning remains, as in Ep10–14):

| Lang | Lint | Owner ceiling | Hook | Card starts | Kapila found (T2) | Scene 10 ends |
|---|---|---|---|---|---|---|
| en | 52.74 s | ≤53 | 2.57 s | 8.2 s | 34.4 s | 90% |
| hi | 51.75 s | ≤52 | 2.78 s | 7.8 s | 33.9 s | 90% |
| gu | 51.34 s | ≤51.5 | 2.75 s | 8.3 s | 34.5 s | 91% |
| te | 52.40 s | ≤52.5 | 2.70 s | 8.0 s | 34.4 s | 91% |
| mr | 53.19 s | ≤53.5 | 2.82 s | 8.2 s | 36.0 s | 91% |

- The lint letter rates are still the 2026-11-16 calibration (mr from one render). gu/te have rendered 2.75–3.3 s over the estimate before (Ep12); at these figures every language should still land under 57 s, and most inside 55 s. The main session may want `pipeline lint --calibrate` before voicing.

## Why this shape
- **Dramatic irony.** Sarga 40 opens with Brahma foretelling the end (1.40.3), then follows the princes who do not know it. The verse card puts that verse on screen at about 8 s, so the elephants, the discovery and the rush play under the viewer's knowledge. The 55 s eleven-scene shape is needed for the eight events; a 35 s shape would drop the elephants or the rush.
- **Two turns.** T1 is the verse card (who keeps the earth, and the fire of his anger). T2 is scene 8, the princes finding Kapila with the horse grazing near him (1.40.25–26), at 34–36 s.
- **Main loop:** the earth's keeper called a thief: what happens when they meet him? It closes in scene 10 with the Hum (1.40.29–30), ending at 90–91% of runtime by lint (the Hum is spoken from about 84–87%). Scene 11, the heaps of ash, is its consequence and the end of the sarga.

**Next card alternatives (owner's choice at G1):**
- "Anshuman's Search" (chosen: the first event of sarga 41, 1.41.1–5).
- "The Grandson's Quest" (hi आगे: पौत्र की खोज; gu આગળ: પૌત્રની શોધ; te తర్వాత: మనవడి అన్వేషణ; mr पुढे: नातवाचा शोध). Same event without the name.
- "Sagara Waits" (hi आगे: सगर की प्रतीक्षा; gu આગળ: સગરની પ્રતીક્ષા; te తర్వాత: సగరుని నిరీక్షణ; mr पुढे: सगरांची प्रतीक्षा). From 1.41.1 (पुत्रांश्चिरगताञ्ज्ञात्वा); quieter.

## Angle and hook
**Contradiction that pays off the card:** they called the earth's keeper a thief (1.40.2–3, 27–28).

| Language | Hook | Spoken |
|---|---|---|
| en | "They called the earth's keeper a thief." | 2.57 s |
| hi | "धरती के धारक को ही उन्होंने चोर कहा।" | 2.78 s |
| gu | "ધરતીના ધારકને તેમણે ચોર કહ્યો." | 2.75 s |
| te | "ధరణిని ధరించేవాడినే దొంగ అన్నారు." | 2.70 s |
| mr | "पृथ्वीधारकालाच त्यांनी चोर म्हटले." | 2.82 s |

- **Frame 0:** Kapila seated in meditation on the right, the sacred horse grazing on the left in a deep hollow under the earth. Muted, it reads as "a sage and the missing horse".
- Every hook has a finite verb and is under 2.9 s.
- **Rejected hooks** (full tables in each `hooks.json`): "One sound from Kapila turned sixty thousand to ash" (the most compelling single fact, now allowed, but over 3.0 s in every language, en 3.49 s, and it spends the payoff); "Four elephants as big as mountains hold up the earth" (used as the engagement line instead); "The thief they hunted had stolen nothing" (true across sargas 39–40, but less concrete).

## Beats (11 scenes)
| Beat | Scene | Content (locator) |
|---|---|---|
| H1/H2 | 1 | the earth's keeper called a thief (1.40.2–3, 27–28) |
| C | 2 | Brahma to the frightened gods: the whole earth is Vasudeva's (1.40.1–2); 0.5 s silence |
| T1 | 3 | verse card 1.40.3: as Kapila he bears her always; the fire of his anger will burn Sagara's sons; 0.5 s silence |
| E | 4 | the princes tell Sagara they slew mighty beings yet found no horse, no thief (1.40.7–9) |
| E | 5 | Sagara, angry, sends them to dig again; they rush to Rasatala (1.40.10–12) |
| E | 6 | Virupaksha, an elephant like a mountain, bears the earth on his head (1.40.13–14) |
| E | 7 | three more, south, west and north; they circle each in reverence (1.40.16–23); engagement title |
| T2 | 8 | in the northeast they find Kapila, the horse grazing near him (1.40.24–26) |
| E | 9 | taking him for the thief, they rush at him with spades, ploughs, trees and rocks (1.40.27–28); 0.4 s silence |
| P | 10 | Kapila, in great anger, utters one sound: "Hum" (1.40.29–30); main loop closes |
| N | 11 | all sixty thousand sons of Sagara burned to heaps of ash (1.40.30); Next card |

## Silences, loop and engagement
- **Silences:** 0.5 s after scene 2 (before the card), 0.5 s after the verse card, 0.4 s after scene 9 (before the payoff).
- **Loop type:** composition. Scene 11 reuses frame 0's framing (Kapila right, the horse grazing left); between them now lie the heaps of ash with the dropped tools.
- **Engagement (A4):** title card on scene 7 (the wonder beat): "How many elephants hold the earth?" (6 words). Answer in the video: four (Virupaksha in scene 6, three more in scene 7; 1.40.13–23). hi धरती कितने दिग्गज थामे हैं?; gu ધરતી કેટલા દિગ્ગજ ધરે છે?; te భూమిని ఎన్ని దిగ్గజాలు ధరించాయి?; mr पृथ्वी किती दिग्गज धरतात?
  - **Alternative:** "Who did they call a thief?" (answer: Kapila, scenes 8–9).
  - **Pinned comment (review F8):** "In Valmiki's telling, how many elephants hold up the earth? (VR 1.40.13–23)"

## Fidelity notes (replaces the sensitivity plan, owner instruction 2026-11-26)
**Narrated in the text's own terms, in every language:**
- Brahma's prophecy: "the fire of his anger will burn Sagara's sons" (कोपाग्निना दग्धा भविष्यन्ति, 1.40.3), also shown on the verse card.
- The princes' report that they slew mighty beings (सत्त्ववन्तश्च सूदिताः, 1.40.8).
- Sagara's anger (समन्युः, 1.40.10).
- The princes taking Kapila for the thief and rushing at him with spades, ploughs, trees and rocks (1.40.27–28; en names ploughs, trees and rocks for length).
- Kapila's great anger (रोषेण महताविष्टः) and the sound "hum" (हुंकारमकरोत्, 1.40.29–30).
- "All sixty thousand sons of Sagara were burned to heaps of ash" (भस्मराशीकृताः, 1.40.30, with दग्धा from 1.40.3).

**Left out only for length:** Madhava's queen (1.40.2b); the ruin foreseen and the thirty-three gods going back (1.40.4–5); the thunder-like roar (1.40.6); the list of beings slain (1.40.8b); the earthquake when the elephant shakes his head (1.40.15); the names Mahapadma, Saumanasa and Bhadra (1.40.18, 20, 22); the asking after Saumanasa's well-being (1.40.21); the sons' delight on seeing the horse (1.40.26b); the words of their cry, "stay, stay… you have stolen our horse… know, fool, we are Sagara's sons" (1.40.28–29a).

**Depicted as the text says** (chalk illustration, no gore beyond the text):
- Kapila (`kapila`, new; review V1–V2) as a sage with clear chalk-drawn eyes, brows, nose and a short black beard, warm brown skin with a soft golden glow, black matted hair, warm golden-yellow cloth, bare neck and wrists, empty hands in his lap, golden halo; distinct from Valmiki, Vishvamitra and Vasishtha. In scene 10 his eyes are wide open and his brows drawn together in great anger, the face still noble (V6). Seated is a depiction choice; the narration does not claim it.
- The sons (`sagara_prince`, new) as one large rigable prince per scene: palms joined before Sagara (4), stepping into the shaft with a spade (5), bowing to Virupaksha (6), a hand laid on Bhadra's foreleg (7, समालभ्य), rushing at Kapila with a plough raised in his right hand and a rock gripped in his left (9; V7: carried, not dropped). In scene 7 a band of open board separates him from the leg; only his outstretched hand touches it (V5).
- The elephants (`diggaja`, new): Virupaksha in warm stone-grey and ochre, Bhadra in warm ivory-white (snow-white in the text), each bearing a slab of the earth with tiny hills and forests on his head.
- The burning (scene 10; V4): a low wide band of golden-orange flame and white-gold radiance no taller than Kapila's seated shoulder, spreading flat along the ground to the left edge, so it never reads as a column or mushroom cloud; a dropped plough dark within it. No figure is shown in the flames.
- The ash (scene 11, `ash_heaps`, new; V3): low heaps of warm pale ash-grey ash with a faint ochre tint, warm grey-white smoke wisps, dropped spades and a plough.
- The horse (`yajna_ashva`, reused): grazing calmly, head and neck bare apart from the marigold garland (no bridle, rope or reins).
- Brahma and the gods stay as the series' lotus and orbs of light (`brahma_light`, `devas_light`); sarga 40 gives Brahma no form, as in Ep11 and Ep14 (review open question 1). Scene 2's sky is now plain dark board (V3).

## Engine v3 (chalk puppets)
- **Composition:** 1–2 large figures per scene, side or three-quarter, limbs clear, open board around every head and halo; the slab of earth and the lotus stay below the top third. No stray walkers or crowds; no Greek or Western architecture (the hollow is plain rock); explicit warm colours; no silver or cool-blue words.
- **New tokens** (added to `profiles/characters/ramayana.json`): `kapila`, `sagara_prince`, `diggaja`, `ash_heaps`. Reused: `yajna_ashva`, `sagara`, `brahma_light`, `devas_light`. `sagara_sons_lights` and `dug_earth` are no longer used, because the owner asked for the sons as men.
- **Seeds:** 17004 and 17006 unchanged; scenes changed after the review take the 171xx pattern: 17101 (scene 1, Kapila token), 17102 (2, dark board sky), 17105 (5, V7), 17107 (7, V5), 17108 (8), 17109 (9, V7), 17110 (10, V4, V6), 17111 (11, Kapila and ash tokens). 17003 unused (verse card).
- **Rig notes:** per scene in each `script.md`. Heads ≤3°, forearms ≤6°, feet, seated legs and hooves pinned, no walk cycles, locked stage; the fire wave, halo, smoke and embers move as elements.

## Applied learnings (data/reports/latest_insights.json, 2026-11-26T10:52:05+0530)
- **A1** (anecdote, n=41): partly applied. Stakes are in the first line; the card reveal starts at 7.8–8.2 s (earlier than the 18–25 s window, because Brahma's answer opens the sarga); the second turn is at 34–36 s. The eleven-scene shape is kept for the sarga's eight events.
- **A2** (anecdote, n=1): applied. Hooks are 2.57–2.82 s, written natively, each with a verb.
- **A3** (anecdote, n=41): partly applied. 51.3–53.2 s by lint, under every owner ceiling, not in the lower half.
- **A4** (anecdote, n=41): applied on screen. The share prompt on scene 7 is "How many elephants hold the earth?", answered in scenes 6–7.

## Risks and checks
- **Hindi:** no line has more than two commas (scene 7 has two; scene 9 uses hyphen pairs, कुदाल-हल और पेड़-पत्थर).
- **Unreviewed languages:** gu, te and mr are `unreviewed-language`. Native checks are listed in each `script.md`: gu ધરે છે, te విరూపాక్షం… ధరించింది and పైబడ్డారు, mr पर्वतासम and मस्तकी.
- **en TTS:** "Kupila", "Vaasudayva", "Viroopaaksha", "Rusaatulaa", "Suggura", "Hoom"; check the transcripts at G2.
- **Image risks:**
  - Kapila may come out with jewellery or a crown, or look like Valmiki (white beard): regenerate or klein-edit.
  - The prince may read as a boy: he must have a short beard.
  - The elephants may lose the slab of earth or grow extra legs; Bhadra may drift green if rendered as cool white.
  - The fire wave in scene 10 may rise into a column or mushroom shape: keep it flat and low.
  - The horse may get a bridle (Ep14 lesson).
  - No Greek columns or stray figures anywhere in the hollow.

## Recommended G1 choices (story review, confirmed by the coordinator)
The reviewer and the coordinator recommend these; the owner confirms or changes them at G1:
- **Fidelity:** the owner's 2026-11-26 instruction (no softening; text as it stands) governs narration and visuals.
- **Next card:** "Anshuman's Search" (1.41.1–5).
- **Engagement line on scene 7:** "How many elephants hold the earth?" (answer: four, 1.40.13–23).
- **Brahma:** the lotus and orbs of light (sarga 40 gives him no form).
- **Thumbnail:** scene 6 (Virupaksha) with "WHO HOLDS THE EARTH?".
- **Pinned comment (F8):** "In Valmiki's telling, how many elephants hold up the earth? (VR 1.40.13–23)".
- **Packager (F8):** add no Vishnu gloss, Ganga descent, Bhagiratha or naming of the sea to titles, descriptions or comments.

## Story-review fixes applied (content/C0017/review.md, 2026-11-26)
No must-fixes.
- **Recommended, applied:**
  - F4: te scene 3 ఆయన కోపాగ్నికి (was ఆ); paid for by dropping వారు in te scene 5.
  - V1, V2: `kapila` token rewritten (clear chalk-drawn eyes, brows, nose and beard; warm brown skin with a soft golden glow; warm golden-yellow cloth; bare neck and wrists; empty hands).
  - V3: `ash_heaps` token in warm pale ash-grey with an ochre tint and warm grey-white smoke; scene 2 "a plain dark board sky".
  - V4: scene 10 flame is a low wide band no taller than Kapila's seated shoulder, spreading flat to the left edge.
  - V5: scene 7 open board between the prince and the elephant's leg; only his outstretched hand touches it; the slab stays below the top third.
- **Optional, applied:**
  - F1 (hi): scene 7 पुत्रों ने सबकी परिक्रमा की; scene 9 कपिल को चोर समझ…; scene 6 shortened to धरती थामे था to hold the 52 s ceiling.
  - F3 (gu only): scene 2 restores ડરેલા; paid for by પર્વત શો (scene 6), the dropped ને (scene 5) and બળી (scene 11).
  - V6: scene 10 Kapila's eyes wide open, brows drawn together in great anger, the face still noble.
  - V7: scene 5 set at the far edge of the sacrificial ground with a small fire altar behind; scene 9 the prince carries a rock in his left hand and the plough in his right (nothing dropped).
- **Optional, recorded as length omissions:** F3 for te (భయపడిన, +0.85 s over 52.5 s) and mr (भ्यालेल्या or भीत, over 53.5 s).
- **Skipped (coordinator):** F2 ("spades" in en scene 9).
- **Not the scriptwriter's:** F5 and F6 (native checks: te scene 6 gender, gu hook agreement, mr हुंकार दिला vs केला), F7 (G2 checks), V8 (image and G2 checks).
- **Rig notes** in each script.md updated for scenes 5, 7, 9 and 10.
