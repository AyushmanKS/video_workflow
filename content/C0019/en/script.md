# Bhagiratha's Tapas | Ramayana Ep 17

- Language: en (English) · scenes: 11 · words: 139 · lint estimate **52.83 s** (basis letters; target 45–55 s by the 2026-11-26 rule, hard limit < 60 s; owner ceiling for en 53.0 s)
- Edition: vulgate (southern recension), sa.wikisource; verse numbers cross-checked on valmikiramayan.net (Internet Archive copy)
- Beat: Bala Kanda sarga 42 as Vishvamitra tells it to Rama. It opens on 1.42.1 and pays off the Ep16 card ('King Anshuman') in scene 2. When Sagara dies, the people choose Anshuman as king. He entrusts the kingdom to his son Dilipa and wins heaven by fierce tapas on a Himalayan peak. Dilipa finds no way to bring Ganga and dies of illness, and his son Bhagiratha rules. Bhagiratha is childless; he leaves the kingdom to his ministers and, set on Ganga's descent, does tapas at Gokarna (arms raised, five fires, eating once a month, thousands of years). Brahma comes with the gods and offers a boon. Palms joined, Bhagiratha asks that Ganga's water wet his forefathers' ash and lift them to heaven, and then for a son so the Ikshvaku line does not fail. Brahma says so be it, but warns that the earth cannot bear Ganga's fall and only Shiva can hold her (verse card 1.42.24), and he leaves for heaven. The episode stops where the sarga stops (1.42.25).
- Fidelity (owner standing instruction 2026-11-26): narrated in the text's own terms with no softening; see `strategy.md` § Fidelity notes. Anything left out is left out only for length.
- Engine: v3 (chalk puppets). Every `visual` is composed for Kathputli rigging: 1–2 large figures per scene in side or three-quarter view, limbs clear, open board around heads, every figure 'a hand-drawn chalk illustration', positive phrasing only, explicit warm colours. Scene 1 uses seed 19017; scenes 2–9 use 19002–19009 and scene 11 uses 19011 (scene 10 is the verse card). Image prompts remain the creative director's to refine; the strings are identical in every language (visual parity).
- Tokens: reused `anshuman`, `brahma_light`, `devas_light`; `dilipa` and `bhagiratha` are defined in `profiles/characters/ramayana.json`. The ash in scene 8 is described inline as a cold, dashed vision (the `ash_heaps` token carries smoke, embers and tools).
- Loop type: composition (scene 11 returns to the opening's centered full-length framing on the raised rock; five ember points echo the bowls on the foreground shelf at y=58–66%, as the lotus rises and Bhagiratha joins his palms at chest).
- Silences: 0.5 s after scene 6 (before the turn), 0.4 s after scene 7 (before the payoff), 0.5 s after scene 10 (verse card, before the question); 0.18 s elsewhere.
- Engagement question (spoken last, and the title of scene 11): **Who alone could hold Ganga?** (answer in the video: Shiva, scene 10, 1.42.24).
- Next card: `next_card` = "Next: Shiva's Promise" (1.43.1–3). The engine draws one title per scene and scene 11's title is the question, so the Next card is not drawn in this cut; it is offered for the description, pinned comment and caption (see strategy.md, open question 1).
- Thumbnail: scene 1 image (Bhagiratha among five fires), headline "A KING AMID FIVE FIRES" (shares no word with the title).

English is voiced by Kokoro af_heart. TTS respellings: Unshumaan (Anshuman, as in Ep14–16), Suggura (Sagara, as approved in Ep13–16), Dileepa (Dilipa), Bhageeratha (Bhagiratha), Gungaa (Ganga, as in Ep16), Gokurna (Gokarna), tuppus (tapas, as in Ep10–13), Brahmaa (Brahma), Sheeva (Shiva). Listen at G2 for Bhageeratha and Gokurna (new). The hook carries no respelling.

## Hook: selected

**A childless king asked first for his dead.** (contradiction (relationship/order; 1.42.11, 17–20), spoken 2.82 s, 26/30; rewritten 2026-11-30: the earlier hook, Bhagiratha: ancestors first?, was a headline fragment with no finite verb)

## Hooks (rubric /30: Curiosity, Emotion, Specificity, Speed, Resonance, Accuracy)

| # | Hook | Type | s | C | E | S | Sp | R | A | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 ✔ | A childless king asked first for his dead. | contradiction (relationship/order; 1.42.11, 17–20) | 2.82 | 5 | 4 | 4 | 4 | 4 | 5 | 26 |
| 2 | A king with no son asked first for his dead. | contradiction (1.42.11, 17–20) | 2.82 | 5 | 4 | 4 | 4 | 3 | 5 | 25 |
| 3 | Bhagiratha had no son; he asked for the dead. | contradiction with the name (1.42.11, 17–19) | 2.91 | 4 | 4 | 5 | 4 | 3 | 5 | 25 |
| 4 | A childless king put his dead before a son. | contradiction (1.42.17–20) | 2.82 | 5 | 4 | 4 | 4 | 4 | 3 | 24 |
| 5 ✘ | Bhagiratha: ancestors first? | contradiction (relationship/order; 1.42.17–20) | 1.99 | 5 | 4 | 5 | 5 | 4 | 5 | 28 |
| 6 | Bhagiratha asked for the dead, then a son. | contradiction with the name (1.42.18–20) | 2.74 | 4 | 4 | 5 | 5 | 3 | 5 | 26 |
| 7 | The earth could not bear Ganga's fall. | forbidden detail (1.42.24) | 2.49 | 4 | 3 | 4 | 5 | 4 | 5 | 25 |
| 8 | King Anshuman left his throne for a mountain. | reversal (pays off the Ep16 card; 1.42.3) | 3.07 | 4 | 3 | 4 | 1 | 4 | 4 | 20 |
| 9 | Only one god could hold the falling Ganga. | number / payoff tease (1.42.24) | 2.82 | 5 | 3 | 3 | 4 | 4 | 5 | 24 |
| 10 | He stood in five fires for thousands of years. | sensory / number (1.42.13–14) | 3.07 | 3 | 3 | 5 | 1 | 4 | 5 | 21 |
| 11 | Three kings ruled, and none could bring Ganga. | contrast (1.42.1–14) | 3.07 | 4 | 3 | 4 | 1 | 4 | 3 | 19 |

✘ = disqualified (headline fragment without a finite verb, or over the owner ceiling); see `hooks.json` for each reason. Ties go to accuracy, then resonance.

Second opinion: `hookscore.py` (2026-11-30) scored the selected English line 36/100, WEAK; weakest property CURIOSITY, no formula matched (its top pick, 'A childless king put his dead before a son.' at 43, misstates the order of the two requests, so the rubric's accuracy score rules it out). The old fragment scored 28/100. This English-only score is advisory and does not override the six-criterion accuracy-led rubric.

## Narration

1. A childless king asked first for his dead.
2. When Sagara died, the people made Anshuman king.
3. He gave his son Dilipa the throne, and won heaven by tapas on a Himalayan peak.
4. Dilipa found no way to bring Ganga; he died of illness, and his son Bhagiratha ruled.
5. Childless Bhagiratha left his ministers to rule, and sought Ganga at Gokarna.
6. Arms raised amid five fires, eating once a month, he did tapas for thousands of years.
7. Pleased, Brahma came with the gods and offered a boon.
8. He asked that Ganga's waters wet his forefathers' ash and lift them to heaven.
9. Then he asked for a son, to keep his line alive; so be it, said Brahma.
10. But earth could not bear her fall, he warned; only Shiva could hold her.
11. Brahma left for heaven. Who alone could hold Ganga?

## Read in one breath (storyteller check)

Read aloud start to finish as one telling before lint. Each scene ends at a natural breath; the opening is one full sentence with a finite verb, and later scenes grow out of the one before: the childless king's strange first wish → the people crown Anshuman → he gives the throne to Dilipa and wins heaven by tapas → Dilipa finds no way and dies; Bhagiratha rules → childless, Bhagiratha leaves for Gokarna, for Ganga → the long tapas → Brahma and the boon → the forefathers' ash, heaven → a son; so be it → the earth cannot bear her fall; only Shiva → Brahma leaves; the question. Speech is reported; the only question is the last line.

> A childless king asked first for his dead. When Sagara died, the people made Anshuman king. He gave his son Dilipa the throne, and won heaven by tapas on a Himalayan peak. Dilipa found no way to bring Ganga; he died of illness, and his son Bhagiratha ruled. Childless Bhagiratha left his ministers to rule, and sought Ganga at Gokarna. Arms raised amid five fires, eating once a month, he did tapas for thousands of years. Pleased, Brahma came with the gods and offered a boon. He asked that Ganga's waters wet his forefathers' ash and lift them to heaven. Then he asked for a son, to keep his line alive; so be it, said Brahma. But earth could not bear her fall, he warned; only Shiva could hold her. Brahma left for heaven. Who alone could hold Ganga?

## Scene table

| # | Beat | Starts at (s) | Est. s | Pause | Title card | Locator (vulgate) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | H1/H2 hook (contradiction) | 0.6 | 2.82 | 0.18 |  | VR 1.42.11, 17–20 |
| 2 | C (the people choose Anshuman; pays off the Ep16 card) | 3.6 | 3.24 | 0.18 | King Anshuman | VR 1.42.1 |
| 3 | E, first reveal (Anshuman gives the throne to Dilipa, wins heaven by tapas) | 7.0 | 5.15 | 0.18 |  | VR 1.42.2–4 |
| 4 | E (Dilipa finds no way; dies; Bhagiratha rules) | 12.4 | 5.56 | 0.18 |  | VR 1.42.5–10 |
| 5 | C2 (childless Bhagiratha leaves for Gokarna, for Ganga) | 18.1 | 5.32 | 0.18 | Bhagiratha | VR 1.42.11–12 |
| 6 | E (arms raised, five fires, once a month, thousands of years) | 23.6 | 5.65 | 0.5 |  | VR 1.42.13–14a |
| 7 | T (Brahma comes with the gods; a boon) | 29.7 | 3.57 | 0.4 |  | VR 1.42.14b–16 |
| 8 | P1 (the forefathers' ash wet by Ganga, heaven) | 33.7 | 5.15 | 0.18 |  | VR 1.42.17–19 |
| 9 | P2 (a son for the line; so be it; main loop closes) | 39.0 | 4.32 | 0.18 |  | VR 1.42.20–22 |
| 10 | verse card 1.42.24 (earth cannot bear her fall; only Shiva) | 43.5 | 4.65 | 0.5 |  | VR 1.42.23–24 (card) |
| 11 | N (Brahma leaves; spoken engagement question) | 48.7 | 3.41 | 0.18 | Who alone could hold Ganga? | VR 1.42.25 |

First reveal: scene 3 starts at about 7.0 s (rule: by 8–10 s). Main loop: which childless king put the dead first, and would it work? It closes in scene 9 (the son and 'so be it'), ending at about 82% of runtime by lint. Scene 10 names Shiva, the answer to the spoken question in scene 11.

## Rig notes: puppet direction (engine v3, for `rig.json`)

Motion stays small and logical around the drawn key pose (PROJECT_CONTEXT §30): whole figures sway on their strings (marionette rule), heads ≤3°, forearms ≤6° at the elbow, standing feet and kneeling knees pinned, no walk cycles; fire, lamp, light and water move as elements (brightness, drift), never scaled; every action returns to the drawn pose. Locked stage in every puppet shot.

| # | Figures / elements | Intended motion | Shot | Accent | Seed |
| --- | --- | --- | --- | --- | --- |
| 1 | Bhagiratha (sole centered figure, full-length side profile on raised rock, exactly two arms joined overhead); five separate ground bowls on the foreground shelf at y=58–66%, one flame each | the whole figure sways ≤2° on its strings and settles, raised arms stay with the shoulders; head still; feet pinned; each flame flickers ≤1.5 px; embers drift | WS | divine | 19017 |
| 2 | Anshuman (large, seated on the throne, three-quarter facing left, near hand raised in blessing, bow leaning on the throne) | the blessing forearm lifts ≤5° at the elbow and returns; head turns ≤3°; hips and feet pinned; the bow stays with the throne | MS | ayodhya | 19002 |
| 3 | Anshuman (seated in meditation on a Himalayan rock, right); the warm glow above | torso breathes; head bows ≤2° and returns; hands pinned to the knees; the glow brightens slowly (element) | WS | divine | 19003 |
| 4 | Dilipa (large, seated, right, three-quarter facing left, hand at his brow); the oil lamp | head bows a further ≤3° and lifts; the hand at the brow moves with the head and forearm; seated pose pinned; the lamp flame flickers ≤1.5 px | MS | ayodhya | 19004 |
| 5 | Bhagiratha (large, left, standing three-quarter facing right, crown in both hands); the empty throne; far peaks | both forearms lower ≤5° toward the throne and return, the crown attached to the near hand; head turns ≤3° toward the peaks; feet pinned; dust drifts (element) | MS | ayodhya | 19005 |
| 6 | Bhagiratha (large, side view facing right, both arms raised, lean, long matted locks); two fires; crescent moon | the whole figure sways ≤2° on its strings, arms held with the shoulders; locks still; feet pinned; fires flicker ≤1.5 px; embers drift; the moon stays still | MS low | divine | 19006 |
| 7 | Brahma as a golden lotus of light (left); the gods as orbs; Bhagiratha (right, three-quarter facing left, palms joined, looking up) | the lotus pulses in brightness and its rays turn slowly; each orb drifts ≤6 px on its own; Bhagiratha's head lifts ≤3°, joined hands stay with the forearms; feet pinned; embers glow; godrays | EWS low | divine | 19007 |
| 8 | Bhagiratha (large, kneeling side view facing left, palms joined); the lotus above left; the faint dashed vision of cold ash and golden water (lower left) | torso bows ≤3° from the hip and returns; knee and foot pinned; the dashed water ribbon shimmers and drifts ≤2 px (element); the lotus pulses | MS | divine | 19008 |
| 9 | the lotus (upper middle) with a fan of golden rays; Bhagiratha (right, standing, head bowed, palms joined) | on 'so be it' the rays brighten once and settle; Bhagiratha's head bows ≤3°; feet pinned; embers glow | WS | divine | 19009 |
| 10 | verse card | chalk card, no puppet; verse-only time kept | card |  |  |
| 11 | Bhagiratha (centered full-length on the same raised rock, palms joined at chest, face lifted); compact lotus and orbs at middle-left; five ember points across the opening shelf at y=58–66% | the lotus and orbs rise ≤10 px (translation only) and dim slowly; Bhagiratha's head lifts ≤2°; feet pinned; embers glow; locked stage | WS | divine | 19011 |

## Verse card (scene 10)

> गङ्गायाः पतनं राजन् / पृथिवी न सहिष्यते। / तां वै धारयितुं राजन् / नान्यं पश्यामि शूलिनः॥
> Valmiki Ramayana 1.42.24 (vulgate)

Meaning: "O king, the earth will not bear the fall of Ganga; to hold her, O king, I see none but the trident-bearer." Chosen on merit: it is the sarga's turn (the boon is granted, but the earth cannot take it), it names Shiva (the answer to the closing question), and it leads into sarga 43. Four pādas of eight syllables; sa.wikisource and valmikiramayan.net read it alike (गङ्गायाः / गंगायाः is only a spelling of the nasal). The narration gives the meaning while the card is on screen; the verse is not recited.

## Teaser

VR 1.42.25 (vulgate): तमेवमुक्त्वा राजानं गङ्गां चाभाष्य लोककृत्। जगाम त्रिदिवं… Brahma speaks to the king, addresses Ganga, and goes to heaven; the sarga ends. The spoken question (Who alone could hold Ganga?) is the episode's last line. Next card text: Next: Shiva's Promise (1.43.1–3: Bhagiratha worships a year on the tip of his toe and Shiva promises to bear Ganga on his head; read only for the label, not narrated).

## Sources (edition: vulgate; sa.wikisource text, numbers cross-checked on valmikiramayan.net)

- VR 1.42.1 (vulgate (sa.wikisource)): when Sagara had died (कालधर्मं गते), the people (प्रकृतीजनाः) chose the righteous Anshuman as king; pays off the Ep16 card
- VR 1.42.2 (vulgate (sa.wikisource)): Anshuman was a very great king; his son was the renowned Dilipa
- VR 1.42.3 (vulgate (sa.wikisource)): entrusting the kingdom to Dilipa (तस्मै राज्यं समादिश्य), he performed very fierce tapas (तपस्तेपे सुदारुणम्) on a lovely Himalayan peak; the verse gives no purpose for it
- VR 1.42.4 (vulgate (sa.wikisource)): after his years of tapas in the ascetics' forest he attained heaven (स्वर्गं लेभे); the number varies: द्वात्रिंशच्छतसाहस्रं (sa.wikisource) / द्वात्रिंशच्च सहस्राणि (valmikiramayan.net); not narrated
- VR 1.42.5–6 (vulgate (sa.wikisource)): Dilipa, hearing of his grandfathers' killing, his mind struck by grief, reached no decision: how the descent of Ganga, how their water rite, how to deliver them
- VR 1.42.7 (vulgate (sa.wikisource)): to him was born the most righteous son named Bhagiratha
- VR 1.42.8–10 (vulgate (sa.wikisource)): Dilipa performed many sacrifices and ruled thirty thousand years; without reaching a decision about raising them, he died of illness (व्याधिना… कालधर्ममुपेयिवान्), went to Indra's world, having anointed Bhagiratha king (thirty thousand years and Indra's world not narrated, length)
- VR 1.42.11–12 (vulgate (sa.wikisource)): Bhagiratha, a righteous royal sage, was childless (अनपत्यः) and wished for offspring; entrusting the kingdom to his ministers, devoted to the descent of Ganga (गङ्गावतरणे रतः), he undertook long tapas at Gokarna
- VR 1.42.13–14a (vulgate (sa.wikisource)): arms raised (ऊर्ध्वबाहुः), among five fires (पञ्चतपाः), eating once a month (मासाहारः), senses conquered; thousands of years passed in that fierce tapas
- VR 1.42.14b–16 (vulgate (sa.wikisource)): Brahma, well pleased, came with the hosts of gods and said: I am pleased with your tapas; choose a boon
- VR 1.42.17–19 (vulgate (sa.wikisource)): Bhagiratha, palms joined, said: if you are pleased, let all of Sagara's sons receive water from me; their ash wetted by Ganga's water, may all my great-grandfathers go to heaven for ever
- VR 1.42.20 (vulgate (sa.wikisource)): and I ask for offspring, so that our line, the line of the Ikshvakus, does not sink: let this be my other boon (एष मेऽस्तु वरः परः)
- VR 1.42.21–22 (vulgate (sa.wikisource)): Brahma replied: a great wish; so be it (एवं भवतु), blessings on you, furtherer of the Ikshvaku line
- VR 1.42.23 (vulgate (sa.wikisource)): this is Ganga, Himavat's eldest daughter; let Hara be engaged to hold her (not narrated as a separate line; Shiva named from 1.42.24)
- VR 1.42.24 (vulgate (sa.wikisource)): the earth will not bear Ganga's fall; to hold her I see none but the trident-bearer (शूलिनः) (verse card)
- VR 1.42.25 (vulgate (sa.wikisource)): having spoken so to the king and addressed Ganga, the maker of worlds went to heaven with all the gods and the Maruts; the sarga ends
- VR 1.43.1–3 (vulgate (sa.wikisource)): Next-card label only: Bhagiratha worships for a year on the tip of his toe; Shiva, Uma's lord, promises to bear the mountain-king's daughter on his head (not narrated)
- https://sa.wikisource.org/wiki/रामायणम्/बालकाण्डम्/सर्गः_४२ (raw wikitext, accessed 2026-11-27)
- https://www.valmikiramayan.net/utf8/baala/sarga42/balasans42.htm (live site returned HTTP 500 on 2026-11-27; read via https://web.archive.org/web/2024id_/https://www.valmikiramayan.net/utf8/baala/sarga42/balasans42.htm, accessed 2026-11-27)
- https://sa.wikisource.org/wiki/रामायणम्/बालकाण्डम्/सर्गः_४३ (Next-card label only, 1.43.1–3, accessed 2026-11-27)

## Accuracy notes

- Every narrated fact maps to a verse in `research/report.md`. Speech is reported; there are no quotation marks. `quote_src` is set on scenes 9–10: scene 9 speaks Brahma's own words ('so be it', एवं भवतु, 1.42.22) and scene 10 is the verse card. Scenes 7–8 are reported speech, so `quote_src` was removed there (2026-11-30).
- Hook: the childless king (अनपत्यः, 1.42.11) whose first boon is for the dead (1.42.17–19) and whose second is a son (एष मेऽस्तु वरः परः, 1.42.20).
- Scene 2: 1.42.1 (कालधर्मं गते… सगरे प्रकृतीजनाः। राजानं रोचयामासुरंशुमन्तं). Scene 3: 1.42.2–4; the kingdom entrusted to Dilipa (समादिश्य), very fierce tapas on a Himalayan peak, heaven gained (स्वर्गं लेभे). The verse gives no purpose for Anshuman's tapas, so none is narrated (valmikiramayan.net's note that it was for Ganga is commentary).
- Scene 4: 1.42.5–10; Dilipa reaches no decision (निश्चयं नाध्यगच्छत) on Ganga's descent and the water rites, dies of illness (व्याधिना… कालधर्ममुपेयिवान्), and Bhagiratha is anointed king.
- Scene 5: 1.42.11–12; childless (अनपत्यः), the kingdom placed with the ministers (मन्त्रिष्वाधाय), devoted to Ganga's descent (गङ्गावतरणे रतः), long tapas at Gokarna (गोकर्णे).
- Scene 6: 1.42.13–14a; arms raised (ऊर्ध्वबाहुः), five fires (पञ्चतपाः), eating once a month (मासाहारः), thousands of years (वर्षसहस्राणि).
- Scene 7: 1.42.14b–16; Brahma, pleased, comes with the hosts of gods (सुरगणैः सार्धम्) and bids him choose a boon (वरं वरय).
- Scene 8: 1.42.17–19; palms joined (कृताञ्जलिपुटः); that Sagara's sons receive water from him and, their ash wetted by Ganga's water (गङ्गायाः सलिलक्लिन्ने भस्मनि), go to heaven.
- Scene 9: 1.42.20–22; offspring so the Ikshvaku line does not sink (नावसीदेत् कुलं च नः); Brahma: so be it (एवं भवतु).
- Scene 10 (verse card): 1.42.23–24; the earth will not bear Ganga's fall (पृथिवी न सहिष्यते); none but the trident-bearer can hold her (नान्यं पश्यामि शूलिनः). 'Shiva' renders शूलिन् and हर (1.42.23).
- Scene 11: 1.42.25; Brahma goes to heaven (जगाम त्रिदिवम्). The question is answered in scene 10.
- No later tradition is used: no Bhagiratha-prayatna idiom, no Puranic Dilipa or Raghu stories (the cow Nandini), no Kamadhenu, no Jahnu (sarga 43), no Shiva's matted locks (sarga 43), no Ganga as a goddess figure.
- The CE and Goldman were not checked, so there are no `[CE]` tags.
- Estimated seconds: 52.83 (lint, scene seconds [2.82, 3.24, 5.15, 5.56, 5.32, 5.65, 3.57, 5.15, 4.32, 4.65, 3.41], pauses 2.84 s, lead/tail 1.15 s).

## Applied learnings

Source: `data/reports/latest_insights.json` (generated 2026-11-27T14:26:48+0530). Approved rules (storytelling skill incl. the 2026-11-26 performance rules, O1/O5, lint) win; these anecdotes only choose among options the rules allow. `conflicts` is empty and ignored.

- **A1** (anecdote, n=46; F1): Prefer the 35 s beat shape (turn T at 18–25 s) unless the story needs 45/55 s, and state the stakes by H2
  - Partly applied. The stake is in the first sentence (A childless king asked first for his dead.) and the first reveal (Anshuman gives up the throne and wins heaven by tapas, scene 3) starts at about 7.0 s, inside the 8–10 s rule; the turn (Brahma's arrival, scene 7) starts at about 29.7 s. The 35 s shape is not used: the approved 2026-11-26 rule sets 45–55 s by default, and sarga 42 runs through three kings (Anshuman, Dilipa, Bhagiratha) to Brahma's boon and warning. Conflict noted: A1 prefers the 35 s shape; the approved rule wins.
- **A2** (anecdote, n=1; F2): Keep the hook ≤3.0 s with the stakes in the first sentence and frame 0 ≥70% drawn; write the first line natively short, not translated
  - Applied. The hook (A childless king asked first for his dead.) is 2.82 s by lint, under the 3.0 s limit and the 2.9 s aim (above the 2.2 s lint advisory, a warning only), written natively in English as one full sentence with a finite verb (rewritten 2026-11-30; the earlier headline fragment broke the narration-style rule), with the stake (a childless king's first boon goes to the dead) in the first sentence. Frame 0 is Bhagiratha with arms raised among five fires, readable muted and at least 70% drawn at frame 0 (O5).
- **A3** (anecdote, n=46; F12): Stay inside 35–55 s and aim for the lower half unless density needs 55 s (rank correlation −0.53)
  - Partly applied. 52.83 s by lint, inside 35–55 s and under the owner's ceiling for en (53.0 s), but not in the lower half. Conflict noted: A3 says aim for the lower half; the approved 2026-11-26 rule (45–55 s by default, from the Episodes 1–11 report) wins. Left out for length: Anshuman's years of tapas (1.42.4, numbers differ between the two sources), Dilipa's sacrifices, thirty thousand years and Indra's world (1.42.8, 10), Bhagiratha's conquered senses (1.42.13), Ganga as Himavat's eldest daughter (1.42.23), Brahma addressing Ganga and leaving with the Maruts (1.42.25, only 'left for heaven' kept in en and hi).
- **A4** (anecdote, n=46; F13): Use the ≤6-word engagement line as a share prompt with a real answer in the text and compare shares/reach next time
  - Applied. The engagement question (Who alone could hold Ganga?) is the last spoken line and the on-screen title of scene 11; its answer, Shiva, is spoken in scene 10 (1.42.24, also on the verse card). The same question is offered for the pinned comment and the Instagram first comment, so shares/reach can be compared with Ep16.

**applied_learnings:** A1 (partly applied: stakes in the first line, first reveal by 8–10 s; 35 s shape not used, conflicts with the approved 45–55 s rule), A2 (applied: native full-sentence hook with a finite verb, under 2.9 s; above the 2.2 s advisory), A3 (partly applied: under the owner's ceiling, not the lower half; conflicts with the approved 45–55 s rule), A4 (applied: the question is the spoken last line and the scene-11 title).
