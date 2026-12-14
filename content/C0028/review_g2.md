# C0028 G2 review (reviewer, 2026-12-14)

Inputs: qa.md en #311, hi #318, te #319, mr #320 (all WARN); contact sheets en/te/mr (hi shares stills). No native listen; te/mr unreviewed-language.

## Scores
- en: Visual 90, Audio 80 (music_under_speech 11.1 dB vs >=12)
- hi: Visual 90, Audio 70 (speech_rate scene 5 -37%; duration 56.40 s; speaker_consistency pass after scenes 1-2 regenerated)
- te: Visual 90, Audio 60 (CER scene 8 0.154 warn-only; speech_rate scene 5 -27%; duration 58.00 s)
- mr: Visual 90, Audio 55 (CER scenes 7/8 0.176/0.152 warn-only; speech_rate scene 5 -35%; duration 59.27 s)

## Visual
- Frame 0 readable; captions in safe zones; verse slide 6 Devanagari clean (stick = draw-in).
- Second deer in scenes 1 and 10 clean; 00/09 loop holds. Scene 8 sage raises one arm (original kept, not a defect).
- text_artifacts / character_similarity skipped (tools missing); manual look only.

## Fixes
1. BLOCKING (mr, scriptwriter): 59.27 s is 0.73 s under the hard limit; trim scene 5 list to reach <=56 s.
2. BLOCKING (te, scriptwriter): 58.0 s is above the 57 s lint ceiling; same scene 5 trim.
3. OPTIONAL (hi, scriptwriter): 56.4 s; scene 5 trim would reach ~54 s.
4. OPTIONAL (creative-director): king rust-orange in scene 5 vs gold elsewhere; reads as mood.
5. OPTIONAL: listen to te scene 8, mr scenes 7-8 (CER warns likely spelling noise).
6. OPTIONAL: music bed ~1 dB lower would clear music_under_speech.

## Recommended waivers
lint_hook (all), music_under_speech (all), speech_rate scene 5 (hi/te/mr, comma pauses), narration_asr (te/mr, warn-only), duration_target hi. Do not waive duration_target te/mr: fix by trimming.

## Scene 5 trim
Worth a G1 re-approval of that one line: removes one list item, story unchanged. Scene 5 is slow in every take because Maya pauses at each comma of the short-word list; join items with "and" instead of commas.
