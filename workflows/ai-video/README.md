# AI video workflow: start here

This folder holds everything needed to resume the **AI video track**. That track is a second series in shorts-studio, built from reference videos the owner supplies. It runs alongside the Ramayana Shorts and uses the same YouTube and Instagram accounts.

**To resume in a new chat:**
1. Read this file.
2. Read [STATUS.md](STATUS.md).
3. Continue from the first unchecked step.

Read the other files only when that step needs them.

| File | Read it when |
|---|---|
| [STATUS.md](STATUS.md) | Always. It says where we are and what comes next |
| [01_REFERENCE_STUDY.md](01_REFERENCE_STUDY.md) | The owner drops a new reference video |
| [02_STORYBOARD.md](02_STORYBOARD.md) | Writing a new storyboard for G1 |
| [03_PRODUCTION.md](03_PRODUCTION.md) | Making keyframes, motion clips, the edit and the sound |
| [04_PUBLISH.md](04_PUBLISH.md) | Packaging, G3 and scheduling |
| [LTX_SETUP.md](LTX_SETUP.md) | The video model is missing or broken |
| `ltx_split_text_encode.patch` | Reinstalling LTX; this patch is required on 16 GB |

## Rules (owner decisions; they stack on the project's CLAUDE.md)
- **Same accounts as Ramayana.** The niche is given per video by the owner, with references.
- **Languages: en, hi, te.** A video with no narration is one picture and sound, with a per-language title card, title and caption.
- **Posting slots:** agreed per video at G3. Never on weekends; not 17:00–20:00 IST; avoid the Ramayana slots. The YouTube cap is 6 uploads per 24 h, shared with Ramayana's 4 per day.
- **Same three gates:**
  - G1: the storyboard (and script, if there is narration).
  - G2: the final videos.
  - G3: video, metadata and time per platform.

  The owner approves in chat and records approvals in their own terminal. Agents never run `pipeline approve` or `pipeline publish`; publishing goes through `/publish` only.
- **Zero cost, all local:**
  - Z-Image Turbo for keyframes.
  - LTX-2.3 q4 for motion.
  - Kokoro or Maya 2 if there is narration.
  - Music and SFX synthesised in code (no downloaded tracks).
- **Take only the technique from references.** Never copy clips, frames, audio, characters, logos or text.
- **Mythology videos follow the source text.** Use beats that are in the text, and cite the parva or kanda.
- **Memory:** 16 GB Mac. One heavy model at a time (`data/heavy.lock`). Ramayana jobs have priority.
- **Commit and push after every completed step.** Never commit `data/`, `references/`, `models/`, `out/` or media.
- **Keep chats small.** One stage per chat. State lives in files: this folder, `content/<ID>/` and the manifests.

## Where things are
| What | Where |
|---|---|
| Reference inbox (gitignored) | `shorts-studio/references/` |
| Reference analyses | `data/refs/<name>/` (`study.json`, `shots.jpg`, `cuts.jpg`) |
| Analyzer | `python -m pipeline refstudy` (`pipeline/refstudy.py`) |
| Style profiles | `profiles/styles/<style>.json` |
| Episodes | `content/C00xx/` (`manifest.json`, `storyboard.md`, …) |
| LTX tool, venv and models | `data/anim_lab/ltx-2-mlx`, `data/anim_lab/venv-ltx`, `data/anim_lab/models/ltx-2.3-mlx-q4` |
| Earlier LTX test results | `docs/ANIMATION_RESEARCH.md` |
| Overview doc | `docs/AI_VIDEO_TRACK.md` |
