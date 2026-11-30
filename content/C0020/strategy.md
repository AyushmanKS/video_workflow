# Strategy: C0020 — The Descent of Ganga

## Story choice

Continue directly from Episode 17's closing question ("Who alone could hold Ganga?") and its "Next: Shiva's Promise" card. Tell Bala Kanda sarga 43 (1.43.1–41) in order after a hook taken from 1.43.5–6. Verified 2026-11-30 on sa.wikisource and the archived valmikiramayan.net: the liberation of Sagara's sons is the sarga's last verse (1.43.41), so the episode ends on it. Sarga 44 (Brahma names her Bhagirathi and Tripathaga, the water rites) is set up by the card "Next: Bhagirathi", not narrated.

Told in the text's own terms (owner standing instruction 2026-11-26): Ganga's pride and intent to carry Shiva into Patala, Shiva's anger, Jahnu's anger and drinking her, her release through his ears. No later retelling is used.

## Hook and payoff

| Language | Selected hook | Lint estimate |
|---|---|---:|
| en | Ganga meant to sweep Shiva underground. | 2.74 s |
| hi | गंगा शिव को पाताल बहा ले जाना चाहती थीं। | 2.78 s |
| te | గంగ శివుని పాతాళానికి లాగాలనుకుంది. | 2.70 s |
| mr | गंगेला शिवालाच पाताळी न्यायचे होते. | 2.65 s |

A relationship reversal from the text (1.43.6): the river aims at the god who has just agreed to hold her. Each hook is one native sentence with a finite verb. Scene 2 pays off Episode 17; the first reveal (Shiva's anger, scene 3) starts at about 7.6–8.9 s. The main loop closes ironically in scenes 9–10 at about 85% of runtime: she does reach the underworld, but to wash the forefathers' ash into heaven. The last spoken line is a question answered in scene 8 (Jahnavi, through Jahnu's ears; verse card 1.43.38). Composition loop: scene 10 reuses frame 0's vertical cascade.

## Episode 18 learning actions

`data/reports/latest_insights.json` (generated 2026-11-30T21:35). All actions are anecdotes; approved rules win.

- **A1:** stakes in line one, first reveal by 8–10 s; the 35 s shape is not used (approved 45–55 s default; the sarga has many necessary events).
- **A2:** native one-sentence hooks under 2.8 s in every language.
- **A3:** about 51 s by lint in all four languages, the lower part of the approved 45–55 s window and about 2 s shorter than Episode 17 (renders have run about 3–4 s over the lint estimate); the spectacle verses 1.43.16–33 are cut for length.
- **A4:** the closing line is a question answered in the episode: en keeps the share prompt ("Which friend knows why she's Jahnavi?"); hi/te/mr are short direct questions after Story QA (hi ≤6 words).

## Shape and visual direction

Ten scenes in every language, same `visual` per scene. Scene 8 is the 1.43.38 verse card (verse-only time). Silences after scenes 6 (before the Turn), 8 and 9 (before the payoff). Frame 0: a cascade of Ganga's light striking the seated Rudra silhouette's topknot, small Bhagiratha lower right; scene 10 repeats that framing over the ash heaps with the sons' lights rising. Jahnu is described inline in scene 7; the creative-director should add a `jahnu` character token and finalise prompts before images.

## Duration and review notes

| Language | Lint estimate |
|---|---:|
| en | 51.07 s |
| hi | 51.73 s |
| te | 51.72 s |
| mr | 51.52 s |

Lint: all four WARN only for the advisory hook duration (>2.2 s; all under the 3.0 s limit). Telugu and Marathi remain `unreviewed-language`.

## Evidence

- Verse table: `content/C0020/research/report.md`.
- Carry-forward actions: `data/reports/latest_insights.json`.
- Prior episode teaser: `content/C0019/strategy.md`.

## Story QA (2026-11-30)

`review.md` fixes 1–8 applied to narration only (visuals, seeds and creative-director edits untouched): en s3/s7/s10 clarified ('knowing her pride, angry …', 'great Jahnu', 'Sagara's sons'); hi s7 'महात्मा जह्नु', s9–10 joined with verbs, question cut to 4 words; te s5 names Bhagiratha, s9 sets up the ash in Rasatala; mr s7 'महात्मा जह्नू', s10 question 'गंगेला जाह्नवी का म्हणतात?'. No 'sage': the text calls Jahnu a sacrificer.
