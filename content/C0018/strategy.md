# Strategy: C0018 (scriptwriter)

**Decision:** strict narrative order, with one flash-forward hook.
- The hook names the image that ends Anshuman's search (his uncles as heaps of ash, 1.41.12) and pays off the Ep15 card in its first word. Scene 2 carries the card title, "Anshuman's Search" (1.41.1–5).
- All of sarga 41 is told in eleven scenes, stopping where the sarga stops: Sagara's death (1.41.26).
- **Card:** "Next: King Anshuman" (hi आगे: राजा अंशुमान; gu આગળ: રાજા અંશુમાન; te తర్వాత: రాజు అంశుమంతుడు; mr पुढे: राजा अंशुमान), the event that opens sarga 42 (1.42.1). Sarga 42 was read only for the label.
- **Owner standing instruction (2026-11-26):** no sensitivity softening; narrate and depict as the text says. No sensitivity plan is written. The production rules (duration, hooks, citations, no later traditions, puppet composition, palette, Hindi commas) still apply.

**Lint estimates** (all pass; only the advisory hook >2.2 s warning remains, as in Ep10–15):
| Lang | Lint | Owner ceiling | Hook | Grief turn (scene 5) | Garuda (scene 7) | Scene 9 ends |
|---|---|---|---|---|---|---|
| en | 52.83 s | ≤53 | 2.82 s | 17.3 s | 24.8 s | 78% |
| hi | 51.91 s | ≤52 | 2.62 s | 17.1 s | 25.5 s | 79% |
| gu | 51.34 s | ≤51.5 | 2.24 s | 17.6 s | 25.3 s | 77% |
| te | 52.07 s | ≤52.5 | 2.19 s | 17.9 s | 25.2 s | 78% |
| mr | 53.19 s | ≤53.5 | 2.32 s | 18.3 s | 26.4 s | 77% |

The lint rates are still the 2026-11-16 calibration (mr from one render). gu and te have rendered 2.75–3.3 s over the estimate before (Ep12). At these figures every language should still land under 57 s; the main session may want `pipeline lint --calibrate` before voicing.

## Why this shape
- **Question-driven.** The hook leaves one question: what can be done for uncles who are only ash? Each later scene answers part of it:
  - the elephants' promise (scene 4) raises hope;
  - the grief (scene 5) and the missing water (scene 6) deepen the question;
  - Garuda (scene 7) and the verse card (1.41.18: worldly water is not fit) turn it;
  - Ganga (scene 9) answers it.
- **Shape.** The 55 s eleven-scene shape is needed for the sarga's nine events.
- **Turns.** T1 is the grief at the ashes (about 17–18 s, at the edge of A1's 18–25 s window). T2 is Garuda (about 25 s).
- **Main loop** closes in scene 9 at 77–79% of runtime. Scenes 10–11 are the sarga's own ending: the sacrifice completed, but no way found to bring Ganga, and Sagara goes to heaven. That ending sets up sarga 42.

**Next card alternatives (owner's choice at G1):**
- "King Anshuman" (chosen; 1.42.1).
- "Anshuman Crowned" (hi आगे: अंशुमान का राज्याभिषेक; gu આગળ: અંશુમાનનો રાજ્યાભિષેક; te తర్వాత: అంశుమంతుని పట్టాభిషేకం; mr पुढे: अंशुमानचा राज्याभिषेक).
- "The Ganga Quest" (hi आगे: गंगा की खोज; gu આગળ: ગંગાની શોધ; te తర్వాత: గంగాన్వేషణ; mr पुढे: गंगेचा शोध). Broader; it names the theme of sargas 42–43.

## Angle and hook
| Language | Hook | Spoken |
|---|---|---|
| en | "Anshuman found his uncles as heaps of ash." | 2.82 s |
| hi | "अंशुमान को चाचा राख के ढेर बने मिले।" | 2.62 s |
| gu | "અંશુમાનને કાકાઓની રાખ મળી." | 2.24 s |
| te | "అంశుమంతునికి దొరికింది బూడిదే." | 2.19 s |
| mr | "अंशुमानला काकांची राख सापडली." | 2.32 s |

- **Frame 0:** Anshuman, standing with bow and sword, his head bowed before the heaps of ash, with the horse grazing at the far left. Muted, it reads as "a prince mourning at ash".
- Every hook has a finite verb and is under 2.9 s.
- **Rejected hooks** (full tables in each `hooks.json`):
  - "Only one river could raise them to heaven": it spends the payoff.
  - "No earthly water was fit for them": abstract without the ash on screen first.
  - "Sixty thousand uncles, and no water for their rites": over 3.0 s in en.

## Beats (11 scenes)
| Beat | Scene | Content (locator) |
|---|---|---|
| H1/H2 | 1 | the uncles found as heaps of ash (1.41.12) |
| C | 2 | Sagara sends his grandson with bow and sword; card title "Anshuman's Search" (1.41.1–5) |
| E | 3 | down the tunnel his uncles dug; the elephants of the quarters (1.41.6–7) |
| E | 4 | circled and asked; each says he will return with the horse (1.41.8–11); 0.4 s silence |
| T1 | 5 | at the ashes he cries out in grief; the horse grazing nearby (1.41.12–14) |
| E | 6 | no water for the offering (1.41.15) |
| T2 | 7 | Garuda, king of birds, swift as the wind, the princes' uncle (1.41.16); engagement title; 0.5 s silence |
| card | 8 | verse card 1.41.18: grieve not; Kapila burned them; worldly water will not do (1.41.17a–18); 0.5 s silence |
| P | 9 | offer it in Ganga; her waters on this ash will lead the sixty thousand to heaven (1.41.19–20); main loop closes |
| E | 10 | Anshuman brings back the horse; Sagara completes the sacrifice (1.41.21–24) |
| N | 11 | no way to bring Ganga; after thirty thousand years of rule Sagara goes to heaven (1.41.25–26); Next card |

## Silences, loop and engagement
- **Silences:** 0.4 s after scene 4, 0.5 s after scene 7, 0.5 s after scene 8.
- **Loop type:** composition. Scene 11 echoes frame 0's framing: a lone figure on the right, three-quarter facing left. In frame 0 it is the prince before the ash; in scene 11 it is the king before Himavat's far snowy peaks.
- **Engagement (A4):** title card on scene 7 (Garuda, the wonder beat): "Which river leads them to heaven?" (answer: Ganga, scene 9). hi कौन-सी नदी उन्हें स्वर्ग ले जाएगी?; gu કઈ નદી તેમને સ્વર્ગે લઈ જશે?; te ఏ నది వారిని స్వర్గానికి చేరుస్తుంది?; mr कोणती नदी त्यांना स्वर्गात नेईल?
  - Pinned comment: "In Valmiki's telling, which river alone could lead Sagara's sons to heaven? (VR 1.41.18–20)"

## Fidelity notes (owner standing instruction 2026-11-26; replaces a sensitivity plan)
**Narrated in the text's own terms, in every language:**
- the uncles as heaps of ash (भस्मराशीकृता, 1.41.12)
- Anshuman crying out in grief (चुक्रोश… वधात् तेषां सुदुःखितः, 1.41.13)
- the search for water for the funeral offering, none found (1.41.15)
- Garuda: lord of birds and the princes' maternal uncle (1.41.16); en only also says "swift as the wind"
- "grieve not" (1.41.17a)
- "Kapila burned them; worldly water is not fit for them" (कपिलेनाप्रमेयेण दग्धाः… सलिलं नार्हसि… लौकिकम्, 1.41.18, also on the verse card)
- the offering to be made in Ganga, whose waters on the ash will lead the sixty thousand to heaven (1.41.19–20)
- the horse brought back and the sacrifice completed (1.41.22, 24)
- no way found to bring Ganga (1.41.25)
- Sagara going to heaven after thirty thousand years of rule (दिवं गतः, 1.41.26)

**Left out only for length:**
- 1.41.2 (praise of Anshuman)
- 1.41.3a–4 (the mighty beings under the earth; salute the worthy, slay obstructors)
- 1.41.7b (the worshippers of the elephant)
- 1.41.8 (asking the elephant's well-being)
- "son of Asamanja" (1.41.9, 13)
- 1.41.17b ("this death is sanctioned by the world")
- "Himavat's eldest daughter" (1.41.19)
- "this ash" (1.41.20; gu, te and mr only)
- the report to the king (1.41.23) and the return to the city (1.41.25a)

**Depicted as the text says** (chalk illustration, no gore beyond the text):
- **Anshuman** (`anshuman`) with the bow and the sword the text gives him (1.41.3, 5). Scene by scene:
  - mourning before the ash (1, 5; kneeling in 5)
  - sent by Sagara (2)
  - looking up at, then honouring, the elephants (3–4)
  - shading his eyes over a dry hollow (6)
  - palms joined before Garuda (7)
- **Elephants** (`diggaja`): warm stone-grey (3) and warm ivory-white (4), each with the slab of earth on its head.
- **Anshuman's sword:** "a sword in a plain brown scabbard at his left hip" in every scene (review V6); the token's quiver kept for Ep14 continuity.
- **Garuda** (`garuda`, new; review V1–V2): the prompt says "a colossal majestic eagle-like bird, a bird's head, a bird's body and a bird's legs throughout" (the name stays in the notes only), golden-brown in side view, wings raised up and back with the far wing above the near wing, talons gripping the rock, because sarga 41 gives him no human form. No crown, jewellery or Vishnu trappings.
- **Ganga's promised waters** (scene 9, a vision of Garuda's promise; review V3): a faint dashed ribbon of warm golden-white water just touching the near edge of the cold heaps, with a few warm golden points of light beginning to rise. Not drawn as a woman, as in Ep09–10.
- **The ash** (scenes 1, 5, 9; review V4): long cold, the embers long dead, no smoke; underground scenes are lit by warm amber light between rock walls, not "at dusk" (review V5).
- **The horse** (`yajna_ashva`): calm and grazing, its head and neck bare apart from the garland. In scene 10 it stands near the altar, and nothing else is shown.
- **Sagara** (`sagara`): pouring an offering at the altar (10); on an ancient Indian sandstone terrace gazing at the far snowy peaks (11).

## Engine v3 (chalk puppets)
- **Composition:** 1–2 large figures per scene, side or three-quarter, limbs clear, open board around heads. Every figure is called "a hand-drawn chalk illustration" (Ep15 G2 lesson). No stray walkers or crowds; no Greek or Western architecture; explicit warm colours; no silver or cool-blue words. The `ganga_light` token (which says "pale silver-white") is not used; scene 9 states warm golden-white instead.
- **Tokens:** new `garuda`. Reused: `anshuman`, `sagara`, `diggaja`, `ash_heaps`, `yajna_ashva`.
- **Seeds:** 18002, 18006, 18010 unchanged; scenes changed after the story review take the 181xx pattern: 18101 (1), 18103 (3), 18104 (4), 18105 (5), 18107 (7), 18109 (9), 18111 (11). 18008 unused (verse card).
- **Rig notes:** per scene in each `script.md`. Heads ≤3°, forearms ≤6°; feet, kneeling knee, talons and hooves pinned; Garuda's wings lift ≤4° at the shoulder joint; no walk cycles; water, lights, smoke and fire move as elements.

## Applied learnings (data/reports/latest_insights.json, 2026-11-26T15:27:49+0530)
- **A1** (anecdote, n=41): partly applied. Stakes are in the first line; T1 comes at 17.1–18.3 s; the 55 s eleven-scene shape is kept for nine events.
- **A2** (anecdote, n=1): applied. Hooks are 2.19–2.82 s, written natively, each with a finite verb.
- **A3** (anecdote, n=41): partly applied. 51.3–53.2 s by lint: under every owner ceiling, but not in the lower half.
- **A4** (anecdote, n=41): applied on screen. The share prompt on scene 7 is answered in scene 9.

## Risks and checks
- **Hindi:** no line has more than two commas (scenes 4 and 8 have two).
- **Unreviewed languages:** gu, te and mr are `unreviewed-language`; native checks are listed in each `script.md`. Notably te scene 2 కొడుకుల కోసం… పంపాడు (review F1), gu રડી પડ્યો vs પોક મૂકી (review F7), mr आक्रोशला vs आक्रोश केला.

## Story-review fixes applied (content/C0018/review.md)
- Must-fix F1 (te): scene 2 "సగరుడు కొడుకుల కోసం మనవడిని విల్లు, ఖడ్గంతో పంపాడు." (hook unchanged, 2.19 s).
- Recommended, applied: F2 (hi/gu/mr "with" the bow and sword, not "giving"); F3 (docs, te note, insights citation); V1, V2, V3, V4, V6.
- Optional, applied: F5 (en "each told him"), F6 (hi scene 4, with "वे" dropped from scene 11 to hold ≤52.0 s), V5, V7, V8.
- Optional, skipped: F4 (en +0.66 s, 53.49 s over the 53.0 s ceiling).
- Not the scriptwriter's: F7 (native checks), F8 (G2 checks), F9 (record at G1), V9 (image and G2 checks).
- Recommended G1 choices: Next card "King Anshuman"; engagement line "Which river leads them to heaven?"; thumbnail scene 7 "THE KING OF BIRDS"; quiver kept.
- **en TTS:** "Unshumaan", "Suggura", "Guruda", "Kupila", "Gungaa"; check the transcripts at G2.
- **Image risks:**
  - Garuda may come out with a human torso or arms, or in cool colours.
  - Anshuman may lose the sword, gain a third object, or read as a boy.
  - The elephants may lose the slab of earth.
  - The ash may show figures or bones.
  - The horse may gain a bridle or reins (Ep14 and Ep15 lesson).
  - The terrace may drift Western or Mughal.
  - Figures may render photographically (Ep15 scenes 6–7).
- **Token conflict:** `anshuman` carries a quiver of arrows, which sarga 41 does not mention (open question for the creative director).
