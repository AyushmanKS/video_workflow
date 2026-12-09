# C0027 G2 review (reviewer, 2026-12-09)

Scope: en raw 00/09 and contact sheet viewed, hi contact sheet viewed. te/mr contact sheets not viewed (same stills and rig; te/mr caption rendering not reviewed). Audio judged from tool metrics only. te/mr are unreviewed-language: no native-speaker review, CER warn-only, no native-level judgement claimed.

## Verdicts (automatic verdict WARN in all four; every reject-class check passes)
- en #307, 52.83 s: Story 91, Visual auto not passed (reviewer 74), Audio 80, Final 100.
- hi #308, 55.87 s: Story 91, Visual auto not passed (reviewer 74), Audio 60 not passed (narration_asr, speech_rate; reviewer 66), Final 94.
- te #309, 56.10 s: Story 91, Visual auto not passed (reviewer 72, sheet unseen), Audio 80, Final 94.
- mr #310, 55.40 s: Story 91, Visual auto not passed (reviewer 72, sheet unseen), Audio 80, Final 94.

## near_duplicates (scenes 1 and 10): acceptable as the loop, not blocking
Stills 00 and 09 share the composition (Shatananda telling, Rama and Lakshmana, Vishvamitra). Scene 10 adds the procession frieze, a small seated figure at the altar and the on-screen question, so it reads as "the opening returns, completed". The planned hand-on-heart "wonder" beat appears in scene 2, not scene 1.

## Fixes
1. Optional: scene 10 title overlaps the procession frieze (hi tighter than en). Legible; check in motion.
2. Resolved: the white diagonal stroke over "मुनि" on the verse card is the chalk draw-in mark; the fully drawn frame at 25.6 s (en) is clean.
3. Optional by-ear checks for the owner: hi scene 2 (CER 0.158) and scene 8 (speech −27%); te scenes 1, 9, 10 (CER 0.176, 0.261, 0.194); mr scene 2 (CER 0.235, length ratio 0.82); names Ahalya, Shatananda, Vishvamitra; te/mr verse readings.

## Waivers proposed
- en: lint_hook (2.9 s spoken, under the 3.0 s rule); near_duplicates (loop anchor); chalk_density scene 10 (48.0%, dense architecture reads cleanly); safe_zones (artwork in title zone, as C0023–C0026); music_under_speech (10.5 dB vs 12; alternative: music −1.5 dB).
- hi: lint_hook; duration_target (55.87 s, under 60 s hard limit); narration_asr (check scene 2 by ear); speech_rate scene 8 (slow beat before the cliffhanger); near_duplicates; chalk_density; safe_zones.
- te (unreviewed): lint_hook; duration_target (56.10 s); narration_asr (warn-only); near_duplicates; chalk_density; safe_zones.
- mr (unreviewed): lint_hook; duration_target (55.40 s); narration_asr (warn-only); near_duplicates; chalk_density; safe_zones.

No blocking fixes.
