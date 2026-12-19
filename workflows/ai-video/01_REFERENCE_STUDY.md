# Step 1: Study a reference video

1. The owner drops files into `shorts-studio/references/`. The folder is gitignored and never committed.
2. Run `.venv/bin/python -m pipeline refstudy` (new files only) or `… refstudy references/<file>`. It prints one JSON line per file and writes `data/refs/<stem>/`:
   - `study.json`:
     - duration, aspect, cut times;
     - per shot: length, camera move (static, push-in, pull-out, pan), `subject_motion`, `kind` (`live-motion` or `still-or-camera-only`) and colour;
     - audio: tempo, cuts on hits, dynamics;
     - speech: language, words per minute, first word, timed lines (faster-whisper small, local).
   - `shots.jpg`: one frame per shot.
   - `cuts.jpg`: frames around each cut.
3. Send both sheets to the **reviewer** subagent. Ask for the look, the characters, the structure by time, shot types, transitions, and which shots need real motion versus a faked still. Keep it under 20 lines. Never read the sheets in the main chat.
4. Write `profiles/styles/<style>.json`. Use `anime-fight.json` as the template: format, rhythm, structure, camera mix, live-motion share, shots, transitions, particles, look and prompt suffix, text, audio, motion tiers.
5. If more than about 40 % of shots are `live-motion`, the video needs LTX clips (tier B). Otherwise use tier A only: stills with camera moves.

## Reference 1: `fight.mp4` (2026-12-19)
- 53.7 s, 16:9, 67 cuts, average shot 0.79 s (0.03–4.2 s), about 133 BPM.
- No narration: music and SFX only. 44 of 68 shots are live motion.
- Camera mix: push-in 23, pull-out 17, static 17, pan 11.
- **Look:** 2D anime cel with painted backgrounds and thick linework. Warm ochre and orange against a teal-grey sky. Fire in orange; the second accent is violet. Golden hour, dust haze.
- **Cast:** two consistent original characters (a fire brawler and a card magician). Their designs are not to be copied.
- **Structure:**
  - Cold-open strike, then a weapon close-up and a wide hold.
  - Exchange with a white ink impact frame and a fire-fill flash.
  - Clash with leaps, close-ups and a cross-blast.
  - Dark turn and beam collision.
  - The loser kneels, then is transformed (into a card), and the winner's quiet beat loops back to the start.
- **Transitions:** hard cuts, micro-cuts, ink impact frames, fire flashes, cloak and dust wipes, smoke puffs, embers.
