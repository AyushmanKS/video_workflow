# C0033 Arjuna vs Karna: G2 review (2026-12-19)

**Videos:** `content/C0033/{en,hi,te}/C0033-{lang}.mp4`. 1080×1920, 24 fps, 52.58 s, H.264, AAC 48 kHz stereo. The picture and sound are identical across the three; only the 0–1.2 s title card changes.

## Automated QA (`python -m pipeline aivideo C0033 --qa-only`, results in `qa_aivideo.json`)
All three pass every check:
- Sources present, resolution, fps, duration (target 48–55 s, hard limit < 60 s).
- Stereo audio, loudness −14.1 LUFS, true peak −1.5 dBTP.
- No black segments, no frozen video, no silent gaps.

Short-term loudness follows the arc: the clash builds, the 38–42 s break drops about 4 dB, and the Anjalika strike at 44 s is loudest.

## Reviewer passes
1. **Keyframes:** 9 fixes (re-prompts and klein edits); the owner then approved the keys.
2. **Clips:** 12 LTX clips.
   - Trimmed: 09, 15 and 21.
   - Clip 16 combines two takes: seed 7 for 0.5–2.0 s, then the seed-42 strain at 1.6–2.5 s.
3. **Final sheet:** ready for G2. One question was raised: who is the bowman in beat 7?
   - Confirmed in the main session: key 10 showed Krishna firing the bow, which contradicts the source (Krishna takes up no weapon).
   - Key 10 was regenerated with Arjuna alone (seed 3611) and clip 10 re-rolled. Identity now holds; spike ratio 1.8.

## Known, non-blocking
- Key 23 (the last shot): Arjuna faces the camera instead of being seen from behind. The owner approved the keys as they are.
- Beat 9 (the crown knocked off) and beat 11 (the wheel sinking) read through motion and sound more than in stills.
- Shot 5: the rearing horses have no visible driver.
- The serpent-arrow close-up covers Karna's face with violet energy for about 1 s.

## Owner actions
- **G2:** watch the three mp4s. If approved, record the gate in your terminal.
  - `pipeline approve` hashes `script.json` only; the storyboard and ai-video gates are not wired in yet (see STATUS).
- **G3:** comes after G2 (packaging, then slots agreed per platform). Nothing has been uploaded or scheduled.
