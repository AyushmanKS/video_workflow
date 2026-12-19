# Step 2: Storyboard for G1

1. Create the episode:

   ```
   .venv/bin/python -m pipeline new --topic "<title>" --series "<series>" --episode <n> --category ai-video --style <style> --langs en,hi,te
   ```

   It prints `Created C00xx`. The manifest says `engine_version: 3`, but **do not run `pipeline produce`** on ai-video episodes; it is the chalk engine.
2. Write `content/<ID>/storyboard.md`, using `content/C0033/storyboard.md` as the template:
   - the style and format;
   - the source, cited by parva or kanda;
   - a character lock: look, outfit, weapon, colour code;
   - the beat table (time, beat, tier A or B), mapped onto the style's `structure` and `rhythm`;
   - a production estimate;
   - open questions for the owner.
3. **Accuracy:**
   - Mythology beats must be in the source text.
   - Show it as written, with no softening.
   - Never invent names, weapons or outcomes.
4. If there is narration, write `script.json` per language with the `scriptwriter` agent, and run `pipeline lint <ID>` (35–55 s).
5. Show the owner the beat table in chat. G1 is their chat approval, and they record it in their own terminal. Do not start images before G1.

## Design notes
- **Length:** 48–55 s, with the first reveal by 3–4 s. End on a frame that loops into the first.
- **Language variants without narration:** a 1.2 s title card per language, plus the title and caption in `publish.json`.
- **Clip budget:** about 12 LTX clips of 4 s each, at about 17 min per clip (about 3.5 h overnight). Each clip is cut into 2–5 shots.
