# Story QA — C0024 (Episode 22, Ahalya's Curse, VR 1.47.11–1.48.33)

Reviewer, 2026-12-07. Lint quoted: all four WARN "hook scene spoken 2.7–2.8 s > 2.2 s" (under 3.0 s hard rule); est en 54.14, hi 54.92, te 54.50, mr 54.91 s. Not opened: hooks.json (hook tables read from script.md). Not checked: visual prompts of scenes 2, 6, 9 and the hi/te/mr script.json visuals. en visuals of scenes 1, 4, 7, 8, 10, 11 match the narration and verse table, with figure counts stated. Applied learnings F1 (n=65), F9 (n=1), F14 (n=65) match latest_insights.json (anecdote); 45–55 s rule kept over the 35 s anecdote.

Common passes: every claim has a VR 1.48.x locator (vulgate); no invented quotes; consent told plainly per 1.48.19; Indra's curse non-graphic; Indra as gold-edged sage then orb; "not stone" once, not mocked; first reveal at 8.4–8.8 s; closing question answered in scene 10. No waivers requested.

## Scores
- en 84: faithful and well-timed, but s9 and s10 read as headline fragments.
- hi 76: accurate hook; "संग माँगा" ambiguous; s8/s9 fragments.
- te 74 (unreviewed-language, not a native-level judgement; CER warn-only): clean; "ఆ దుర్బుద్ధి" and verbless hook need native check.
- mr 74 (unreviewed-language): same "संग" problem, inclusive-pronoun slip, s8/s9 fragments.

## Fixes (content/C0024/<lang>/script.json + script.md)
1. BLOCKING hi s4: "और संग माँगा" → "और समागम माँगा" ("संग" reads as "company" and softens the central act).
2. BLOCKING mr s4: "आणि संग मागितला" → "आणि समागम मागितला".
3. BLOCKING en s9: "Ahalya's curse: thousands of years here, living on air, lying in ash, unseen." → "Her curse: thousands of years here, on air alone, lying in ash, unseen." (cut "ancient," from s2 if long).
4. BLOCKING hi s9: "अहल्या को शाप: हज़ारों बरस यहीं…" → "फिर अहल्या को शाप: हज़ारों बरस यहीं, हवा पीकर, राख पर पड़ी, अदृश्य रहोगी।" Re-lint (hi at 54.92 s).
5. BLOCKING hi s8: "गौतम का रूप धरने का शाप: उसी क्षण…" → "गौतम का रूप धरने पर शाप मिला, और उसी क्षण इंद्र का पौरुष गिर पड़ा।"; mr s8: "गौतमरूप घेतल्याचा शाप: त्याच क्षणी…" → "गौतमांचे रूप घेतले, म्हणून शाप; त्याच क्षणी इंद्राचे पौरुष गळून पडले।" Keep word count; native check on mr.
6. OPTIONAL mr s9: "अहल्येला शाप:" → "अहल्येलाही शाप, हजारो वर्षे इथेच, वायू भक्षून, राखेत अदृश्य राहशील।"
7. OPTIONAL mr s6: "आपल्याला वाचवा" → "आम्हा दोघांना वाचवा"; mr s2: "सत्कार घेऊन" → "सत्कार स्वीकारून".
8. OPTIONAL en s10: "Not stone: unseen." → "She would not turn to stone, only vanish from sight." (only if time allows); en s3 "He lived here in tapas" → "He did tapas here"; en s6 "begged" → "urged" (1.48.21).
9. OPTIONAL te s5: "ఆ దుర్బుద్ధి ఒప్పుకుంది" harsh; native to choose "ఆ మూఢురాలు" or "తెలియక కాదు, దుర్బుద్ధితో ఒప్పుకుంది". Native checks on subject-less hook s1, "కనబడక ఉంటావు" s9, "పొందు కోరాడు" s4.
10. OPTIONAL te s7 / hi s7: exclamation fragments acceptable as action beats; safer with a verb, e.g. "గుమ్మంలో గౌతముడు అగ్నిలా వెలుగుతూ నిలిచాడు; ఇంద్రుడు బెదిరాడు."
11. OPTIONAL all: hooks 0.5–0.6 s over the 2.2 s soft limit; shortening not required.
