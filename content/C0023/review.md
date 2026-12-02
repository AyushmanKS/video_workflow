# Story QA — C0023 (Ep21 "Diti's Vow"), reviewer, 2026-12-02

Lint WARN quoted, not re-judged: hook spoken 2.7–2.9 s vs the 2.2 s soft limit.
Scores: en 88, hi 82, te 74 (unreviewed-language), mr 78 (unreviewed-language).

## Passes (all languages)
- Accuracy matches the verse table; no invented dialogue, no softening.
- Scene 8 is the only quote and carries `quote_src`.
- Puranic forty-nine Maruts and the mā-rudaḥ etymology correctly left out.
- Indra as golden orb; cutting drawn as light only; visual prompts positive-only and identical across languages.
- Stake in line 1, stake turn at 8.0–8.9 s, payoff by ~90% of runtime.
- Applied learnings F1 (n=60), F2 (n=1) match latest_insights.json (anecdote); 45–55 s rule kept over the 35 s anecdote.

## Must-fix
1. hi s11: closing question is 7 words; cut to "मरुतों का नाम किसने रखा?" or "बताइए, मरुतों को नाम किसने दिया?". Re-lint.
2. te s11: question is yes/no; prefer "మరుత్తులకు పేరెవరిచ్చారు?". Dropping "Indra agreed" (1.47.8) is acceptable, noted.
3. te s6: "ఆ అశుచి చూసి" → "ఆమెను అశుచిగా చూసి". Native check: "ఇంద్రవధ", verbless hook s1, "కోస్తూనే" s8.
4. mr s10: ambiguous "सातही पुत्र इंद्राने नाव दिलेले मरुत व्हावेत" → "सातही पुत्र मरुत व्हावेत, इंद्राने दिलेल्या नावाने". Native check: literary "करी" in hook.

## Nice-to-have
5. hi s6/s10, mr s6 clipped fragments ("सिर पैरों की ओर", "डोके पायांच्या जागी"); add a verb, e.g. "सिर पैरों की जगह रखकर सो गई".
6. en s9: "crying not to kill him" genders the embryo; 1.46.21 neuter "न हन्तव्यम्" → "crying, 'Do not kill!'".
7. Visual s9: "beams joined like palms" risks drawing hands; keep light beams only.
8. Hooks 0.5–0.7 s over 2.2 s soft limit, under 3.0 s; shortening optional.

Waivers: none requested.
