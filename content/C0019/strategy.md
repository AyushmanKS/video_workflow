# Strategy: C0019 — Bhagiratha's Tapas

## Story choice

Continue directly from Episode 16's "King Anshuman" card. Tell Bala Kanda sarga 42 in order, opening with the people choosing Anshuman (1.42.1), then covering Anshuman and Dilipa's inability to bring Ganga before Bhagiratha's tapas and boon. The episode's central question is which childless king would ask for his forefathers before asking for a son. The turn is Brahma's warning that the earth cannot bear Ganga's fall; the text names Shiva as the one who can hold her. Stop at the end of sarga 42.

The script stays within the text's terms, as required by the owner's 2026-11-26 standing instruction. It does not assign Anshuman a motive absent from 1.42.3, soften the forefathers' fate, or include later retellings. The new card "Next: Shiva's Promise" points to 1.43.1–3 but is not rendered in this episode.

## Hook and payoff

| Language | Selected hook | Lint estimate |
|---|---|---:|
| en | A childless king asked first for his dead. | 2.82 s |
| hi | बेटा न था, पर पहला वर पुरखों का माँगा। | 2.78 s |
| te | కొడుకు లేకున్నా ముందు పితరులకై కోరాడు. | 2.87 s |
| mr | अपुत्राने आधी पितरांसाठी मागितले. | 2.65 s |

Hooks rewritten 2026-11-30: the scripts had carried headline fragments with no finite verb (en "Bhagiratha: ancestors first?", hi "निःसंतान; पहले पितरों का वर।", te "పుత్రుడు లేడు; పితరులకై వరం.", mr "पुत्राआधी पितरांसाठी वर."), which break the narration-style rule (Ep08 G2 rejection). Each new hook is one native sentence with a finite verb, under 2.9 s; alternatives and scores are in each `<lang>/hooks.json`.

This is a relationship contradiction based on Bhagiratha's childlessness (1.42.11) and his two requests, the forefathers first (1.42.17–19), then a son (1.42.20). The first reveal lands in scene 3 at approximately 6.6–7.5 s, within the 8–10 s rule. The main loop closes in scene 9 when Brahma grants the boon; the warning and spoken question follow in scenes 10–11. The last line asks who can hold Ganga, and its answer is in scene 10. The composition loop returns to scene 1's frame in scene 11.

## Episode 17 learning actions

The scripts use the refreshed `data/reports/latest_insights.json` (last snapshot was 1.4 hours old on 2026-11-27). All actions are anecdotal, not conclusions about audience behaviour; approved rules take precedence.

- **A1:** Put the stake in the opening and deliver the first reveal by 8–10 s. The suggested 35 s shape was not used because the approved default is 45–55 s and this sarga has several necessary events.
- **A2:** Use a native-language hook with a verb, under 3 s.
- **A3:** Keep the runtime within 45–55 s and each language's owner ceiling; do not force the anecdotal suggestion to target the lower half when it conflicts with the approved duration rule.
- **A4:** End with the spoken, on-screen question, whose answer is in the episode.

Each language's `script.json` records its action tier, sample size, finding, and application. The per-language `script.md` gives the details.

## Shape and visual direction

Eleven scenes preserve the same story and scene count across en, hi, te, and mr. Scene 10 is the verse card for 1.42.24 and keeps verse-only time. The frame opens on Bhagiratha among five fires and closes on the same composition after the fires have burned to embers. Chalk-puppet motion is deliberately small and follows the drawn pose; verse cards remain still. The positive-only image prompts and character tokens are in the primary-language `script.json`; the creative director must finalize those prompts and add the new character definitions before images.

## Duration and review notes

| Language | Lint estimate | Owner ceiling |
|---|---:|---:|
| en | 52.83 s | 53.0 s |
| hi | 51.91 s | 52.0 s |
| te | 50.38 s | 52.5 s |
| mr | 53.35 s | 53.5 s |

Lint reports the advisory hook-duration warning in all four languages (each hook is below the 3.0 s hard limit). Telugu and Marathi remain in the `unreviewed-language` cohort and need native review; no performance or accent claim is made for them.

## Evidence

- Source and claim table: `content/C0019/research/report.md`.
- Topic research: `content/C0019/research/evidence.md`. Use these results only as captured; they are not a forecast.
- Carry-forward actions: `data/reports/latest_insights.json`.
- Prior episode teaser: `content/C0018/strategy.md`.
