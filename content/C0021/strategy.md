# Strategy: C0021 — Bhagirathi

## Story choice

Continue from Episode 18's closing question ("Which friend knows why she's Jahnavi?") and its "Next: Bhagirathi" card. Tell Bala Kanda sarga 44 (1.44.1–23), the whole sarga, verified 2026-12-01 on sa.wikisource and the archived valmikiramayan.net. Sarga 44 alone fills about 49–52 s, so no other sarga was used to fill it. The hook draws on two facts the series has already told (Himavat's daughter, 1.35.16, Ep11; Jahnu's daughter, 1.43.37–38, Ep18). Sarga 45 appears only as the "Next: The Churning" card.

## Hook and payoff

| Language | Selected hook | Lint estimate |
|---|---|---:|
| en | Ganga had two fathers; Brahma gave a third. | 2.82 s |
| hi | गंगा के दो पिता थे; ब्रह्मा ने तीसरा दिया। | 2.78 s |
| te | గంగకు ఇద్దరు తండ్రులు, ఇక మూడోవాడు. | 2.87 s |
| mr | गंगेला दोन पिता होते, तिसरा मिळाला. | 2.48 s |

This is a relationship-reversal hook from the text: Himavat, Jahnu, and now Bhagiratha (1.44.5). Scene 2 pays off Episode 18 ("Jahnu's daughter"). The first reveal comes in scene 3 at about 7.8–8.8 s: Brahma declares Sagara's sons in heaven for as long as the ocean lasts. Scene 4 raises the stakes with the three kings who failed. Scene 5 closes the hook loop (his eldest daughter, Bhagirathi), and the 1.44.6 verse card follows. A second loop, Brahma's command of the water rites (scene 7), closes in scene 8 at about 80%. The last line sits on the sarga's own blessing for those who tell the tale (1.44.21–22) and then asks the share-prompt question. Sentence loop: the closing question about the third father flows back into the hook.

## Episode 19 learning actions

`data/reports/latest_insights.json` (generated 2026-12-01T01:35). All actions are anecdotes; approved rules win.

- **A1:** stake in line one, first reveal by 8–10 s; the 35 s shape is not used (the approved 45–55 s default applies, and the sarga has enough beats).
- **A2:** native one-line hooks of 2.5–2.9 s in every language.
- **A3:** 52.2–53.6 s by lint after Story QA, inside 45–55 s.
- **A4:** the closing question is answered in scene 5. en is a share prompt ("Which friend knows Ganga's third father?"); hi/te/mr are share prompts with a friend element too (Story QA fix 2).

## Shape and visual direction

Ten scenes in every language, with the same `visual` per scene (placeholders; the creative-director rewrites them). Scene 6 is the 1.44.6 verse card. Silences come after scenes 4, 6 and 7. Frame 0 is Ganga's cascade with the Brahma lotus emblem above it and three small father-emblems (snowy peak, cupped hands, gold circlet), with small Bhagiratha at lower right; scene 10 returns to it calmer. The scenes need `sagara`, `anshuman` and `dilipa` (scene 4) and `vishvamitra` and `rama_teen` (scene 9). The "three emblems" device is a suggestion for the creative-director.

## Duration and review notes

| Language | Lint estimate |
|---|---:|
| en | 52.23 s |
| hi | 53.37 s |
| te | 53.57 s |
| mr | 53.01 s |

Lint: all four return WARN, and only for the advisory hook duration (>2.2 s; all are under the 3.0 s limit). Telugu and Marathi remain `unreviewed-language`. The Marathi rate is calibrated from a single render, so its estimate is less certain.

## Evidence

- Verse table: `content/C0021/research/report.md`.
- Carry-forward actions: `data/reports/latest_insights.json`.
- Prior episode teaser: `content/C0020/strategy.md`, `content/C0020/en/script.md`.

## Story QA (2026-12-01)

`review.md` fixes 1–4 and 6 applied to narration only (visual, seed and shot untouched); fix 5 (Brahma in the te hook) not applied, as it ran 3.2–3.9 s. Scene 3 'saved' added in en/hi/mr, not te (time).
