# PROJECT_CONTEXT — shorts-studio

> **Before making any changes, read this entire document, inspect the current project state, verify completed work, identify the last completed workflow stage, and resume from the exact next pending task. Do not repeat completed work or overwrite existing decisions without a documented reason.**
>
> Quick orientation: `python -m pipeline status` shows every content item and its next action. §22 Current status and §23 Next steps are the source of truth for where work stopped.

---

## 1. Vision & objectives
A zero-cost, local-first, multi-agent content studio that discovers opportunities, understands Indian language audiences, writes strong stories, produces 9:16 animated videos with natural narration, publishes on schedule (YouTube first), measures real performance and feeds learnings back into the next production.
- **Owner:** a single creator on a MacBook Air (Apple M5, 16 GB RAM).
- **Channel:** YouTube "Knowledge PowerBank" (rename to **Chalk Tales** pending, §27) + Instagram @aks.chalk.tales.
- **First series:** *RAMAYANA — The Epic in Chalk* (Valmiki Ramayana, chalkboard style, English + Hindi).
- **Hard constraints:** no paid APIs, subscriptions or credits; commercial-use licenses only; human approval before any public release.

## 2. Architecture overview
```
                ┌──────────── Claude Code (judgement) ─────────────┐
 research ─▶ audience ─▶ strategy ─▶ script ─▶ [G1 script] ─▶ creative direction
 (subagents in .claude/agents, skills in .claude/skills)          │
                └──────────────────────────────────────────────────┘
                                   │ files in content/<ID>/
                ┌──────────── Python pipeline (deterministic) ─────┐
 voice ─▶ language QA ─▶ images ─▶ render ─▶ video QA ─▶ [G2 final]
 metadata ─▶ schedule ─▶ [G3 publish] ─▶ publish ─▶ analytics ─▶ optimize ─▶ next
                └──────────────────────────────────────────────────┘
 state: content/<ID>/manifest.json + data/studio.db (SQLite)
```
- **Engines (pre-existing, kept):**
  - `studio.py`: script → voice → images → audio mix → render → thumbnail.
  - `chalk.py`: chalkboard renderer and sound design.
  - `veena.py`: Hindi TTS.
  - `styles.py`: visual presets.
  - `publish.py`: YouTube and Instagram uploader.
- **New layer:**
  - `pipeline/`: orchestration CLI, database, research, QA, analytics and scheduling.
  - `.claude/agents/`: 5 active subagents + 1 dormant (§3).
  - `.claude/skills/`: storytelling, content-pipeline runbook, audio-mix, and the manual-only publish skill.
  - `profiles/`: languages, voices and characters.

## 3. Agents (`.claude/agents/*.md`)
Consolidated 2026-11-16 from 10 to 5 active + 1 dormant (owner decision O10; spec in `docs/WORKFLOW_AUDIT.md` §18.3). The retired definitions are kept for history in `docs/retired-agents/` (outside `.claude/agents/`, because Claude Code scans that folder recursively and would still load them).

| Agent | Role | Main outputs | Tools |
|---|---|---|---|
| series-planner | Per arc: episode map, teaser chain, language plan, profile updates with evidence (was trend-researcher + content-strategist + audience-localizer) | `content/series/<series>.md`, profile diffs | Read/Write/Edit, Bash (`pipeline research`, `trending`), Web |
| scriptwriter | Source verification (verse table with edition), hooks, scripts for every language within the 35–55 s word budgets; must pass `pipeline lint` (absorbs per-episode localization) | `research/report.md`, `<lang>/hooks.json`, `script.json`, `script.md` | Read/Write/Edit, Bash, Web |
| creative-director | Positive-only prompts with `{character}` tokens, character bible, reference sheets, regeneration requests; no longer judges its own images | `visual`/`seed` fields, `profiles/characters/*.json` | Read/Write/Edit, Bash, Web |
| reviewer | Subjective Story QA before G1, Visual and Audio QA before G2; scores and numbered fixes, never edits (was language-qa + video-qa) | review text saved by the main session as `<lang>/review.md` | Read, Grep, Glob only |
| packager | YouTube and Instagram metadata per language and the G3 bundle text; never uploads, schedules or approves (was publishing-manager) | `<lang>/publish.json` | Read/Write/Edit, Grep, Glob, WebSearch (no Bash) |
| optimizer (dormant) | Activates when ≥30 published variants have 7-day data; evidence-graded recommendations (was optimization-strategist; performance-analyst's steps are now plain `pipeline analytics/report` commands) | `recommendations` table, `data/reports/recommendations.md` | Read/Write, Bash |

Production (voice, images, render, QA, analytics, upload) is the Python pipeline, run by the main session. No agent runs `pipeline approve` or `pipeline publish`; the reviewer and packager have no Bash at all.

All agents share house rules: no fabricated data, cite evidence files or URLs, zero cost, and stop at the gates.

## 4. Execution order & gates
The full table is in `.claude/skills/content-pipeline/SKILL.md`. Summary: `(arc plan) → new → sources + hooks + scripts → visual plan → lint → story review → G1 → voice → images → render → qa → visual/audio review → G2 → metadata + schedule proposal → G3 per platform → /publish → analytics (24h/48h/7d/14d/30d) → optimize (dormant)`.
- **Gates** are recorded by the owner with `python -m pipeline approve <ID> script|final|publish`. G1 requires a `pipeline lint` pass; G2 requires a QA pass or warnings with recorded waivers; G3 is recorded per platform with times and file hashes (roadmap A10/A11, being implemented).
- `produce` refuses to run without G1, and `publish` refuses without G2 and G3.
- **Parallelism:** research per topic, and per-language script/metadata, can run in parallel through subagents. Heavy models never run in parallel (see §8).

## 5. Claude Skills
| Skill | Location | Purpose |
|---|---|---|
| `storytelling` | `.claude/skills/storytelling/` | 35–55 s beat framework and timings, per-language word budgets, hook/loop rules, edition-labelled citations, 7 genre templates, script JSON schema, review checklist |
| `content-pipeline` | `.claude/skills/content-pipeline/` | Runbook: stages, lint before G1, QA-gated G2, per-platform G3, agents, heavy lock, cleanup, recovery |
| `publish` | `.claude/skills/publish/` | Upload/schedule steps; `disable-model-invocation: true`, so only the owner can start it with `/publish` |
| `audio-mix` | `.claude/skills/audio-mix/` | Mix hierarchy, −16 LUFS narration, two-pass −14 LUFS loudnorm, ducking and SFX levels, licensed sources with `licenses.csv`, audio QA thresholds |
| `yt-script`, `yt-package`, `yt-retention`, `yt-viral`, `yt-seo`, `yt-plan`, `yt-audit`, `yt-comment` | `.claude/skills/yt-*` (vendored from Jakeschincariol/youtube-agent-skill @ a2feb21, MIT; see `.claude/skills/_vendor/youtube-agent-skill/VENDORED.md`) | Second-opinion hook scoring, title + thumbnail lint, retention leak analysis (`python -m pipeline retention-csv`), outlier-multiple research, SEO/plan/audit/comment guidance. Skipped: yt-edit, yt-shorts, yt-chapters (long-form only) |
| `skill-creator` | Built into Claude Code (anthropic-skills) | Extend or create skills; not vendored |

Ecosystem review (2026-11-15): the official `anthropics/skills` repository has 19 skills. None cover research, storytelling, video or analytics, so none were installed. Licenses there are per skill, and docx/pdf/pptx/xlsx are source-available, not open source. No MCP server is needed: the YouTube APIs are called directly.

## 6. Tools, models, APIs & licenses
| Purpose | Tool / model | License / cost | Notes |
|---|---|---|---|
| Script drafting (optional) | Ollama + Qwen3 8B | Apache-2.0 | Hallucinates facts; used only with Wikipedia grounding plus a fact-check pass. Premium scripts are written by Claude Code (your existing subscription) |
| Images | Z-Image Turbo 4-bit via mflux 0.24 | Apache-2.0 / MIT | `models/z-image-turbo-4bit` (5.5 GB); about 58 s/image at 576×1024, about 100 s at 768×1344; 8.3 GB peak |
| English voice | Kokoro-82M (`af_heart`) via mlx-audio | Apache-2.0 | Speed 1.04 |
| Hindi voice (retired 2026-11-16) | Veena 3B (`maya-research/Veena`, speaker kavya) | Apache-2.0 | About 5× slower than real time, 9.4 GB peak on MPS bf16; stochastic, so use best-of-3 takes |
| **Hindi voice (current)** | **Maya 2 Native, voice Malini** (Apache-2.0, ungated) via mlx-audio `maya2` | Apache-2.0 | About real-time on the M5 Air; 11 Indian languages + English, 20 voices; built-in number/date normalization; backend `voice: maya2:<Voice>` in studio.py and pipeline/voicepack.py |
| Other Indic voices | ai4bharat/indic-parler-tts (candidate) | Apache-2.0, gated (free HF login) | Untested; needs `HF_TOKEN` |
| Speaker verification | speechbrain ECAPA (spkrec-ecapa-voxceleb) | Apache-2.0 | `pipeline/speaker.py`; voice-consistency guard and QA |
| ASR / QA / caption timing | faster-whisper small (EN), large-v3-turbo (other languages) | MIT | |
| Fonts | macOS system fonts (Chalkduster, Chalkboard SE, Kohinoor, ITF Devanagari, Sangam MN) + libraqm | System / LGPL | Text shaping requires `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib`; `studio.py` re-execs automatically |
| Video | ffmpeg + VideoToolbox | LGPL/GPL | Render is about 1 min per video (measured on the 75–95 s renders of Ep01–05) |
| Research | YouTube Data API v3, Wikimedia pageviews, Google autocomplete (unofficial) | Free (10k YouTube units/day) | **Not available:** Google Trends API (pytrends archived), Instagram/TikTok trend APIs |
| Publishing | YouTube Data API v3 (OAuth, own GCP project "upload-automation") | Free | API uploads were *not* audit-locked in practice (owner made one public). The API audit is still recommended |
| Analytics | YouTube Analytics API v2 | Free | Separate read-only token. No hour-of-day dimension; data lags 1–3 days |
| **Excluded** | macOS `say` voices (Apple SLA: personal non-commercial), IndicF5 (non-commercial training data), MusicGen (CC-BY-NC), FLUX-dev, Remotion (licence for companies with 4+ employees), Wan/LTX video (too slow on the Air) | | |

## 7. Setup (new machine)
```bash
brew install ffmpeg uv ollama libraqm espeak-ng
git clone <repo> shorts-studio && cd shorts-studio
uv venv -p 3.12 .venv && source .venv/bin/activate
uv pip install -r requirements.txt pytest
ollama pull qwen3:8b                        # optional
mflux-save --model z-image-turbo --quantize 4 --path models/z-image-turbo-4bit   # one-time ~31 GB download → 5.5 GB
hf download maya-research/Veena && hf download hubertsiuzdak/snac_24khz
python -c "from faster_whisper import WhisperModel as W; W('small'); W('large-v3-turbo')"
python -m pytest -q tests
```
For credentials, follow `docs/PUBLISHING.md`: create your own GCP project, enable YouTube Data API v3, configure the OAuth consent screen as External/Testing with yourself as test user, create a Desktop client, and save it as `secrets/youtube_client_secret.json`.

## 8. Environment & hardware rules
- **Secrets:** only in `secrets/` (chmod 700, gitignored). Optional `.env` (see `.env.example`, `HF_TOKEN`).
- **Memory (16 GB):** never run two heavy models at once (Qwen, Z-Image, Maya 2, Whisper-turbo); heavy steps hold `data/heavy.lock`. Run `ollama stop qwen3:8b` before images or voice. The fanless Air throttles on long runs, so keep it plugged in.
- **Disk:** 92 GB free at the time of writing. `~/.cache/huggingface/hub/models--Tongyi-MAI--Z-Image-Turbo` (~25 GB of bf16 blobs) can be deleted once `models/z-image-turbo-4bit` exists. The owner decides.

## 8b. Progress & ETA reporting
`python -m pipeline progress <ID>` derives progress from the files each step produces (works for runs already in progress):
- per-step status, done/total, measured seconds per unit, time left
- total time left and clock finish time

Use `--watch N --oneline` for periodic updates; the owner wants an update every few minutes during long runs. Rates are learned into `data/rates.json`. Measured so far: Veena best-of-3 about 2 min per scene, Z-Image 768×1344 about 100 s per image, Kokoro about 1 s per scene, render about 1.5 min per video.

## 9. Production standards (defaults)
- **Format:** 1080×1920, 30 fps, H.264 (VideoToolbox, 12 Mb/s), AAC 192 k.
- **Loudness:** −14 LUFS target (loudnorm); QA accepts −16.5 to −13, true peak ≤ −1 dBFS. Target chain (narration at −16 LUFS, two-pass linear loudnorm): `audio-mix` skill.
- **Duration:** 35–55 s per language, hard limit under 60 s (owner decision O1, 2026-11-16; Ep01–05 ran 74.8–111.2 s under the old 60–95 s rule). `pipeline lint` blocks G1 above a 57 s estimate; final QA rejects ≥60.0 s. 8–11 scenes of 2.5–7 s; word budgets per language in the `storytelling` skill. Show verses on screen with the meaning narrated rather than reciting them in full.
- **Chalk style:** a shared procedural board, a palette limited to white/saffron/gold/green, stroke-by-stroke reveal with chalk stick and dust, whole-board streak-erase transitions, Chalkduster titles with dark halo, word-synced captions with saffron keywords, generated tanpura + bansuri (Bhairavi) score.
- **Chalk SFX gain is permanently reduced: `chalk.CHALK_SFX_GAIN = 0.035`** (30% below the first render). Do not revert. `music_gain` is 0.25.
- **Captions:** grouped by punctuation (including । ॥ —), balanced chunks, `caption_max_chars` per language, no line starting with a Hindi postposition, word timing from Whisper.
- **Presets:** `styles.py` defines pixel, cartoon, whiteboard, papercut, cinematic and chalk.

## 10. Multilingual & localization strategy
- 10 language profiles in `profiles/languages/` (en, hi, mr, bn, te, ta, gu, kn, ml, pa). Each holds Census 2011 audience size, the regional Ramayana traditions that shape expectations, localization guidance, caption font, slot hypotheses and festivals. **Status:** en/hi in use; the other 8 are drafts that need native-speaker review.
- **Rule:** every language version is written originally (audience brief → fresh script). Sanskrit verses stay in Sanskrit in that script, followed by a natural explanation.
- **Voices:** `profiles/voices.json`. Approved: en (Kokoro af_heart); hi, gu and te (Maya 2 Native `maya2:Malini`, since 2026-11-16; Veena kavya retired). The other 6 languages are blocked until a voice is evaluated and a native speaker has listened.
- **gu/te review status (owner decision O9):** the gu and te voices were approved without the native listen the voice policy requires, so both are tagged `review_status: unreviewed-language` in their profiles and analysed as a separate cohort until a native reviewer signs off.

## 11. Research & topic selection
- **Evidence:** `python -m pipeline trending`, and `python -m pipeline research <ID> --query … --wiki … --langs …` (cached 6–24 h; about 200 YouTube units per language).
- **Scoring:** weighted factors in the `series-planner` agent, per arc. Every score cites evidence or is labelled as judgement. Topics are not chosen only because they trend.

## 12. Storytelling & hooks
See `.claude/skills/storytelling/SKILL.md`. Write at least 6 hooks per language, score them on the 6-criterion rubric (curiosity, emotion, specificity, speed, resonance, accuracy), and keep them in `hooks.json` with reasoning. Mythology rules: cite book.chapter.verse, never invent verses or dialogue, label later traditions, depict deities symbolically when in doubt.

## 13. Publishing workflow
`publish.json` (metadata) → `pipeline schedule` (slot experiment: explore each candidate IST slot until it has 3 × 48 h samples, then exploit) → **G3** → `pipeline publish` (private upload with `publishAt`, plus playlist and thumbnail; the publication is recorded in the database). Pinned comment and Related-video link are set manually in Studio. Instagram: `instagram.py` (Instagram API with Instagram Login, v27.0) publishes Reels via a temporary cloudflared tunnel (Meta fetches `video_url`). Scheduling is a self-removing launchd job; see `docs/PUBLISHING.md`. Enabled by the owner on 2026-11-16. It still needs G3 approval for the Instagram post specifically.

## 14. Analytics
`python -m pipeline analytics` takes due snapshots per publication at 24h, 48h, 7d, 14d and 30d. Each snapshot stores public counters, totals (views, watch minutes, average view duration and percentage, likes, comments, shares, subscribers), daily series, traffic sources, top countries and the retention curve. `python -m pipeline report <VARIANT>` produces a markdown report with retention insights and comparisons. Only metrics the API returns are recorded.

**Analytics checkup → understanding → improvement (every new episode).** `python -m pipeline insights [--days N]` (`pipeline/insights.py`, reusing `learn.rolling_ratios` and the report helpers) writes `data/reports/insights-<date>.md` and `data/reports/latest_insights.json`: per variant and platform the latest snapshot age, views, reach, likes, comments, shares, saves, avg watch (Instagram ms → s), watch ratio (avg watch / duration from ffprobe of the mp4, else `features.duration_s`) and shares/saves/likes per reach (per view on YouTube); per-language rolling medians at the same age bucket; findings with tiers; ≤5 carry-forward actions; conflicts. The daily LaunchAgent runs `analytics --insights` at 20:00 (read-only; never publishes). Before scripts the main session runs `analytics` (if the last snapshot is >12 h old) and `insights`; the scriptwriter applies the actions and records `applied_learnings`; the owner sees a 3–5 bullet "Learnings applied" block with the scripts at G1. No new approval.

## 15. Optimization logic
Recommendations carry evidence and a confidence level: low below 5 videos, medium 5–15, high above 15 with a consistent effect. A style or profile change needs medium confidence or better **and** owner approval. Mapping: early drop → hook; mid-video drop → scene pacing or visual; language gap → series-planner / scriptwriter; slot effects → scheduler.

Lightweight loop (`insights`): evidence tiers are **anecdote** (<6 comparable variants or <48 h of data), **directional** (≥6 per group in the same age bucket, ≥48 h) and **confirmed** (a pre-registered experiment met its rule in `learn.py`). Only like windows are compared and raw views never across languages. Actions are testable script guidance inside the approved rules (35–55 s, hook ≤3.0 s, frame 0 ≥70% drawn, engagement line ≤6 words); conflicting signals are listed, never acted on, and anecdotes never override approved rules. The optimizer stays dormant for formal recommendations until ≥30 variants have 7-day data.

## 16. Content database (`data/studio.db`, SQLite, gitignored)
| Table | Contents |
|---|---|
| `contents` | Topic, series, style, status, folder (IDs `C0001…`) |
| `variants` | Language versions (`C0001-hi`), voice, paths, duration |
| `research` | Raw evidence payloads |
| `hooks` | Hook candidates, scores, the selected hook |
| `decisions` | Who decided what and why, including gates |
| `runs` | Stage timings and failures (production time tracking) |
| `qa_reports` | QA results |
| `publications` | Platform IDs, URLs, schedule, slot |
| `analytics_snapshots` | One row per publication per window |
| `recommendations` | Optimizer output |

## 17. Repository structure
```
shorts-studio/
  PROJECT_CONTEXT.md  README.md  requirements.txt  .env.example  .gitignore
  studio.py chalk.py veena.py styles.py publish.py      # engines
  pipeline/  (__main__ CLI, db, research, qa, analytics, schedule)
  .claude/agents/*.md   .claude/skills/{storytelling,content-pipeline,audio-mix,publish}/
  profiles/languages/*.json  profiles/voices.json  profiles/characters/*.json
  content/<ID>/  manifest.json brief.md research/ audience.md strategy.md <lang>/{script.json,hooks.json,publish.json,qa.md,...}
  docs/  (BLUEPRINT.md original free-tools research, PUBLISHING.md credentials and disclosure, upgrade research docs, retired-agents/)
  tests/test_pipeline.py
  out/ models/ data/ secrets/ .venv/   # gitignored
```
**Git:**
- Repository: https://github.com/AyushmanKS/video_workflow (public, branch `main`).
- Commit author for this repo only: `AyushmanKS <AyushmanKS@users.noreply.github.com>`.
- Push auth uses a repo-local credential helper pinned to the AyushmanKS login (`!f() { GH_TOKEN="$(gh auth token --user AyushmanKS)" gh auth git-credential "$@"; }; f`, set 2026-11-30 after the GitHub CLI's active account switched to another account and pushes failed with 403). The Keychain helper is blanked for this repo only, because the Mac's Keychain holds a different GitHub account.
- Before every commit, scan staged files for secrets (`git diff --cached`) and confirm no media or DB files are staged.

**Storage strategy:** videos, audio and images stay out of git (content/** media and out/ are gitignored). Back them up to a cloud drive or external disk, or use Git LFS later if needed. Scripts, manifests and reports are small and versioned.

## 18. Key files
- **`studio.py`**: the CLI production engine. Supports `--out`, `--stop-after`, `--redo`, `--voice` (Kokoro name or `veena:<speaker>`), per-scene `tts`/`speed`/`seed`/`pause`, and Whisper word alignment (`align_words`). It also does caption grouping (`caption_tokens`, `caption_groups`, `POSTPOSITIONS`).
- **`chalk.py`**: board and palette, reveal order (connected-component trace), `plan()` timing, `render()`, `text_scene()` (verse/shloka), `font_for()` for all scripts, `music()` and `sound()` SFX, `thumbnail()`.
- **`veena.py`**: phrase chunking with punctuation pauses, SNAC decode.
- **`publish.py`**: OAuth (`google_credentials`, separate upload and analytics tokens), `youtube_upload` (publishAt, playlist, thumbnail, DB record), `instagram_publish` → `instagram.py` (tunnel + `video_url`, dry run, duplicate guard). `pipeline/igschedule.py` installs and removes the launchd jobs; `pipeline ig-jobs` lists them.
- **`pipeline/__main__.py`**: commands `new status trending research approve done produce takes progress qa schedule publish link analytics report retention-csv`.

## 19. Completed implementation
- 2026-11-15: original pipeline and 6 styles; pixel-art demo.
- 2026-11-15: Episode 01 EN + HI (chalk), Veena Hindi voice, quieter chalk SFX, both published (EN `iAOekr93Rwc`, HI `ATBD85fpgwY`) in playlist "Valmiki Ramayana".
- 2026-11-15: `publish.py` with OAuth; EN uploaded via API and made public by the owner.
- 2026-11-15: **foundation build:**
  - `pipeline/` package and SQLite database
  - research (YouTube + Wikipedia + autocomplete)
  - automated QA, analytics, slot scheduler
  - 10 subagents, 2 skills, 10 language profiles, voice registry, character bible
  - repo hygiene (`.gitignore`, `.env.example`, requirements), unit tests (7 passing)
  - Episode 01 backfilled as C0001 with publications

## 20. Pending implementation
- Analytics read-only token (owner sign-in), then the first real snapshots and reports for C0001.
- Indic Parler-TTS evaluation for mr, bn, te, ta, gu, kn, ml, pa (needs a free HF token from the owner), then native-speaker listens.
- Scheduled analytics: a launchd plist to run `python -m pipeline analytics` daily. The template is not installed yet; the owner decides.
- Optional: YouTube API compliance audit application.

## 21. Known limitations
- **Incident 2026-11-16, Hindi speaker drift:** Veena was called once per short phrase, and short prompts made the speaker identity drift. The result was different female voices and some male voices inside one narration (C0002-hi: 42 of 56 phrases off; published Ep01-hi: 38 of 47 off). Word-level QA could not detect it.
  - **Fix:** scene/sentence-level generation, a stored ECAPA reference for kavya, a speaker guard (similarity ≥0.72, pitch 150–320 Hz) and a QA `speaker_consistency` check that fails the video.
  - **Measured after the fix:** whole-scene takes score 0.81–0.84 against the reference.
  - **Final mechanism: voice-prompt priming.** Veena gets the kavya reference recording (`profiles/voices/hi_kavya_ref.wav` + text) as context before each scene. Drift-prone lines went from 0.26–0.36 to 0.78–0.85 similarity.
  - **QA calibration:** speaker checks use 2.5 s windows, failing on any window below 0.5 or any scene below 0.7. Measured: consistent voice minimum 0.61; known-mixed Ep01-hi median 0.46 with 50% of windows below 0.5. One-second clips are unreliable (the same voice scores as low as 0.57).
  - **Episode 01 Hindi (published) still has the drift.** Re-producing it needs an owner decision (new upload; YouTube can't replace a video file).
- **Data the APIs can't provide:** no Google Trends or Instagram/TikTok trend APIs; YouTube Analytics has no hour-of-day data; Shorts impressions/CTR may be missing from the API.
- **Image model:** Z-Image renders shaded pastel-like chalk, not sparse line art. The stroke reveal is algorithmic, not true artist stroke order.
- **Voice QA is limited:** Whisper CER is a proxy, inflated by digits and spelling quirks. Native listening is the real accent check.
- **Untested profiles:** 8 language profiles are unreviewed drafts.
- **English Episode 01:** some caption lines fell back to a smaller font (fixed for future videos via `caption_max_chars`).
- **Hindi Episode 01 YouTube title** begins with "valmiki ramayana episode 01 hindi:" (pasted manually); the owner may want to edit it.
- **Network:** occasional timeouts to googleapis/wikipedia; research uses retries.

## 22. Current status (update every session)
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army) G3 approved by the owner in their terminal for YouTube and Instagram (en, hi, te, mr).** Waivers (13) and gate:final recorded first (videos en 3bd98572…, hi c6afd5f9…, te bcdf4fd0…, mr 01891d2c…). YouTube 2026-12-18 IST en 12:30, hi 18:30, te 20:30, mr 20:30; Instagram hi 20:15, en 20:30, te 20:45, mr 21:00. Hashes: YT meta en ac1a0206…, hi 2f113354…, te c7066e86…, mr c701891c…; IG meta en 7437ab02…, hi 5a0c883a…, te 3c0e04c5…, mr 10060178…. Next: owner-run /publish (publish-queue add only).
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army) packaging done, awaiting G3:** publish.json en/hi/te/mr by the packager (C0030 keys; synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana; verse card 1.55.2; question "Who rose first from her bellow?", answer the Pahlavas 1.54.18; next card "The Hundred Sons" Ep 30). Title lint 94 all four: en "Shabala's Army vs Vishvamitra | Ramayana Ep 29", hi "शबला की सेना बनाम विश्वामित्र | रामायण भाग 29", te "శబల సైన్యం vs విశ్వామిత్రుడు | రామాయణం భాగం 29", mr "शबलेची सेना विरुद्ध विश्वामित्र | रामायण भाग 29". Promo already present; package-lint pass all four; IG 905–1,021 chars, 5 hashtags; YT desc ≤1,791. te/mr need native review (te verse transliteration, te/mr 1.55.3 body words). gate:final and waivers still to be recorded by the owner in the terminal before G3. Proposed IST Fri 2026-12-18: YouTube en 12:30, hi 18:30, te 20:30, mr 20:30 (pipeline schedule slots); Instagram rotation Ep 29: hi 20:15, en 20:30, te 20:45, mr 21:00. Next: owner gate:final + G3 per platform in their terminal, then /publish (queue).**
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army) G2 approved by the owner in chat ("approved all, waive all warnings"; en/hi/te/mr, all warnings waived); waivers and gate:final to be recorded by the owner in the terminal. Next: packaging → G3 in a fresh session.**
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army) production done, awaiting owner G2:** voice en (Kokoro af_heart), hi/te/mr (maya2:Malini); images en reused by hi/te/mr; reviewer flagged 04 (oversized king, no weapon streaks) → FLUX.2 klein edit seed 23 accepted (seed 41 rejected); 09 had a hard frame edge and no princes → klein could not fix it, so regenerated with Z-Image from the unchanged approved prompt, seed 1109 (of 1109/2209/3309); script.json untouched, G1 hashes still valid; originals in content/C0031/img/orig/. Accepted minor: 03 Shabala large/central, 05 folded hands, 09 bottom band ~17%. rig.json 9 camera-push shots (verse card scene 6 still), rig-qa pass. Renders en 51.83 (#339), hi 58.13 (#340), te 58.87 (#343), mr 55.10 s (#342); te first QA FAIL speaker_consistency (scene 9 pitch 110 Hz, #341) → clip 08 re-voiced (old take te/audio_bad/take1, uncommitted) → pass. All WARN. Reviewer G2 in content/C0031/review_g2.md: no blocking fixes; waivers chalk_density all, lint_hook en/te/mr, duration_target hi/te/mr, music_under_speech en, speech_rate te, narration_asr mr; owner listen mr 5/9, te 9, hi/te endings. Next: owner G2 (waivers + gate:final in their terminal), then packaging in a fresh session.
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army) G1 recorded by the owner in their terminal for en,hi,te,mr** (en da4e52e4…, hi 57139eaa…, te dcf9062c…, mr b800a228…; lint en/te/mr WARN hook only, hi PASS). Next: production in a new session (voice en,hi,te,mr → images → rig.json + rig-qa → render → QA → reviewer → G2).
- **Current status 2026-12-15 IST — C0031 (Episode 29, Shabala's Army, VR 1.54.18–1.55.6a) scripts ready, awaiting owner G1:** created C0031 (en, hi, te, mr; engine v3); insights 2026-12-15 applied (45–55 s rule kept over the 35 s preference; share-prompt question). 10 scenes, verse card scene 7 (VR 1.55.2), first reveal about 8.8 s; lint WARN hook only (hi PASS); est en 52.3, hi 53.6, te 53.81, mr 53.57 s. Question en "Who rose first from her bellow?" (answer: the Pahlavas, 1.54.18). Reviewer Story QA en 86/hi 82/te 82/mr 83 (content/C0031/review.md); blocking hi question length fixed by main; visual prompts positive-only. Next card: The Hundred Sons (1.55.6b–7). Next: owner G1 (`pipeline approve C0031 script --langs en,hi,te,mr`).
- **Current status 2026-12-15 IST — C0030 (Episode 28) /publish run by the owner:** gates OK for all 8 (check-gates-only). Instagram launchd jobs installed for Thu 2026-12-17 IST: hi 20:00, en 20:15, te 20:30, mr 20:45 (com.shortsstudio.ig.C0030-<lang>; Mac must be awake). YouTube en/hi/te/mr added to publish-queue at the approved times (en 12:30, hi 18:30, te 20:30, mr 20:30); queue currently at the daily cap 6 (C0029-en/mr still waiting), the LaunchAgent uploads as the cap frees. Next: verify with `publish-queue list` / `doctor`; video IDs to record once uploaded; pinned comments manual in Studio.
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer) G3 approved by the owner in their terminal for YouTube and Instagram (en, hi, te, mr).** YouTube 2026-12-17 IST en 12:30, hi 18:30, te 20:30, mr 20:30; Instagram hi 20:00, en 20:15, te 20:30, mr 20:45. Hashes: YT meta en 25b6c217…, hi b0f08d75…, te 7b1f0e75…, mr 1c52c3e6…; IG meta en 572e6c89…, hi 77d58952…, te f4bca332…, mr ef38c3bf…; videos as G2. Next: owner-run /publish (publish-queue add only).
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer) packaging done, awaiting G3:** publish.json en/hi/te/mr by the packager (C0029 keys; synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana; cites VR 1.54.1–17, verse on screen 1.54.14; question "Which power did Shabala call greater?", answer a brahmin's power 1.54.14; next card "Shabala's Army" Ep 29). Title lint 94 all four (mobile-cut note only): en "Shabala Breaks Free from Vishvamitra | Ramayana Ep 28", hi "शबला ने तोड़ा विश्वामित्र का बंधन | रामायण भाग 28", te "విశ్వామిత్రుడు, శబల: తిరిగొచ్చిన ఆవు | రామాయణం భాగం 28", mr "विश्वामित्र आणि शबला: शबलेची सुटका | रामायण भाग 28". Promo already present (dry run, no change); package-lint pass all four; IG 849–962 chars, 5 hashtags; YT desc ≤1,724. te/mr need native review (titles, verse translation). Proposed IST Thu 2026-12-17: YouTube en 12:30, hi 18:30, te 20:30, mr 20:30 (pipeline schedule slots); Instagram rotation Ep 28: hi 20:00, en 20:15, te 20:30, mr 20:45. Next: owner G3 per platform in their terminal, then /publish (queue).**
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer) G2 approved by the owner in their terminal for en,hi,te,mr; all warnings waived ("owner G2: approved all, warnings waived"): en 40d85eff… QA #334, hi bc0596af… #335, te e61c62ab… #338, mr 7da84af6… #337. Next: packaging (packager publish.json, title lint, promo, package-lint, IG rotation slot) → G3 in a fresh session.**
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer) production done, awaiting owner G2:** voice en (Kokoro af_heart), hi/te/mr (maya2:Malini); images en (reviewer: still 02 had a stray "25%" text → klein edit accepted, original in content/C0030/img/orig/; klein glow edits on 07/08 broke chalk style and were discarded, originals kept); rig.json 9 camera-push shots (verse card scene 7 still), rig-qa pass; renders en 54.0, hi 58.7, te 55.8, mr 55.5 s; te first QA FAIL speaker_consistency (1-based scenes 7–8) → clips 06–07 re-voiced (old take in te/audio_bad/take1, uncommitted) → pass. QA all WARN (#334 en, #335 hi, #338 te, #337 mr). Reviewer G2 in content/C0030/review_g2.md: no blocking fixes; waivers safe_zones, lint_hook, music_under_speech en/hi, duration_target hi/te/mr, narration_asr te/mr (warn-only); owner listen suggested for mr scenes 2–7 and te scenes 1–2. Next: owner G2 (waivers + gate:final in their terminal), then packaging in a fresh session.
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer, VR 1.54.1–17) G1 recorded by the owner in their terminal for en,hi,te,mr** (en 1776c51f…, hi dfc56d40…, te 238e0c72…, mr 15729341…; lint warn en/hi/mr hook only, te pass). Next: production in a fresh session (voice en,hi,te,mr → images en (risky 3, 2, 6, 1/10, 9) → rig.json + rig-qa → render → qa → reviewer G2); check voiced durations ≤55 s (mr est. 54.89 s).
- **Current status 2026-12-15 IST — C0030 (Episode 28, The King's Answer, VR 1.54.1–17) scripts ready, awaiting owner G1:** created C0030 (en, hi, te, mr; engine v3); analytics refreshed and insights 2026-12-15 (A1/A3 directional partly applied, 45–55 s rule wins; A2 share-prompt question; A4/A5 anecdote native hooks). Research content/C0030/research/report.md (sarga 54, 23 verses vulgate; IITK numbering offset from 1.54.7). 10 scenes, verse card 1.54.14 (scene 7); question "Which power did Shabala call greater?" (a brahmin's power, 1.54.14); next card "Shabala's Army" (1.54.18–23, card only). Visuals by creative-director: existing tokens only, seeds 30001–30010, rope identical scenes 1–3, scene 3 exactly five soldiers; risky image scenes 3, 2, 6, 1/10, 9. Story QA content/C0030/review.md (en 85, hi 82, te 77, mr 76; no blockers); fixes 1, 2, 4, 5 applied, 3 in te only (mr skipped: 56.55 s est.). Lint: te PASS, en/hi/mr WARN hook only; est en 54.04, hi 54.74, te 52.97, mr 54.89 s. te/mr unreviewed-language. Next: owner G1 in their terminal, then production in a fresh session.
- **Current status 2026-12-15 IST — C0029 (Episode 27, Shabala's Feast) G3 approved by the owner in their terminal for YouTube and Instagram (en, hi, te, mr).** YouTube 2026-12-16 IST en 12:30, hi 18:30, te 20:30, mr 20:30; Instagram en 20:00, te 20:15, mr 20:30, hi 21:00. Hashes: YT meta en 9591a946…, hi 5d504b56…, te bbaee654…, mr d55d4581…; IG meta en d48263d0…, hi 83c07589…, te 2b5fa2eb…, mr 340948f2…; videos as G2. Next: owner-run /publish (publish-queue add only).
- **Current status 2026-12-15 IST — C0029 (Episode 27, Shabala's Feast) packaging done, awaiting G3:** publish.json en/hi/te/mr by the packager (C0028 keys; synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana; cites VR 1.53.1–25, verse on screen 1.53.23; question "What was Shabala to Vasishtha?", answer his jewel, wealth, everything, life 1.53.23; next card "The King's Answer" Ep 28). Title lint 98 all four: en "Vishvamitra Wants Shabala: A Crore of Cows | Ramayana Ep 27", hi "विश्वामित्र और शबला: करोड़ गायों की बोली | रामायण भाग 27", te "విశ్వామిత్రుడు, శబల: కోటి ఆవులు | రామాయణం భాగం 27", mr "विश्वामित्र आणि शबला: कोटी गाईंची बोली | रामायण भाग 27" (thumb NOT FOR SALE). Promo applied; package-lint pass all four; IG 862–995 chars, 5 hashtags; YT desc ≤1,661. te/mr need native review (mr description adds "धन" that the mr narration omits). Proposed IST Wed 2026-12-16: YouTube en 12:30, hi 18:30, te 20:30, mr 20:30 (pipeline schedule); Instagram rotation Ep 27: en 20:00, te 20:15, mr 20:30, hi 21:00. Next: owner G3 per platform in their terminal, then /publish (queue).**
- **Current status 2026-12-15 IST — C0029 (Episode 27, Shabala's Feast) G2 approved by the owner in their terminal for en,hi,te,mr; all warnings waived ("owner G2: warnings accepted"): en c9648103… QA #325, hi 9ef8fc33… #329, te 6c1eb2b1… #330, mr 45981015… #333. Next: packaging (packager publish.json, title lint, promo, package-lint, IG rotation slot) → G3 in a fresh session.**
- **Current status 2026-12-15 IST — C0029 (Episode 27, Shabala's Feast) production done, awaiting owner G2:** owner re-recorded G1 for hi,te,mr after the trim (hi 3bce06e0…, te 84435c31…, mr 43544321…); hi/te/mr re-voiced (maya2:Malini); mr scene 4 (1-based, clip 03) failed speaker_consistency and was retaken (a mistaken retake of clip 04 was reverted; old takes in <lang>/audio_bad/, uncommitted). Final renders en 54.40 s (QA #325), hi 50.97 (#329), te 50.70 (#330), mr 48.57 s (#333); all WARN (lint_hook, chalk_density, safe_zones all; narration_asr hi/te/mr; music_under_speech hi/mr; speech_rate te), speaker_consistency pass all. Reviewer G2 content/C0029/review_g2.md: no blocking fixes; optional listens hi scene 4, mr scenes 3/7/9. Next: owner G2 (watch mp4s in Finder; waivers + gate:final in their terminal), then packaging -> G3 in a fresh session.
- **Current status 2026-12-15 IST — C0029 (Episode 27) production paused: hi/te/mr trimmed, awaiting owner re-G1 for hi,te,mr.** Voice en (Kokoro af_heart) and hi/te/mr (maya2:Malini); images en reused by hi/te/mr; reviewer passed 9/10 stills; still 02 back-row soldiers hatched with a FLUX.2 klein edit (seed 23, second prompt accepted; first attempt, gold soldiers with spears, rejected; original in content/C0029/img/orig/). rig.json 9 camera-push shots (scene 8 verse card static), rig-qa pass. First renders: en 54.40 s WARN (QA #325, done); hi 61.77 (#326), te 61.90 (#327), mr 65.77 s (#328) REJECT duration (Maya about 15–20% slower than the lint estimate; mr also failed speaker_consistency). Owner chose the trim (as for C0028): scriptwriter cut hi −14.6%, te −14.6%, mr −18.6% (dropped sugarcane/honey/wine in scene 1, queens (te/mr also priests) in 2, the lakh-cows phrase in 5, havya-kavya/yajna in 6, the 800 chariots in 7, कामदोहिनी in hi/mr 9, "my wealth" in mr 8); lint est hi 45.03 WARN hook, te 45.31 PASS, mr 45.22 WARN hook; visuals unchanged. Native review: mr scenes 5 and 8, te scene 6. Next: owner `pipeline approve C0029 script --langs hi,te,mr` in their terminal, then re-voice hi/te/mr (changed scenes regenerate), render, QA, reviewer G2 and owner G2.
- **Current status 2026-12-15 IST — C0029 (Episode 27, VR 1.53 "Shabala's Feast") G1 recorded by the owner in their terminal for en,hi,te,mr.** Scripts: 10 scenes (scene 9 verse card 1.53.23), lint WARN hook only (te PASS); est en 54.14, hi 52.06, te 52.39, mr 54.66 s; reviewer story QA in content/C0029/review.md (en 84, hi 82, te 78, mr 78; no blocking fixes, optional polish applied: court women, hundreds of crores, कामदोहिनी as Shabala's epithet, scene 7 locator 1.53.13–15, 24; scene 3 visual now a court lady). Insights 2026-12-15 applied. Next: production (voice, images, rig, render, QA) in a new session; watch the mr render against 55 s.
- **Current status 2026-12-15 IST — C0028 (Episode 26) G3 complete, both platforms queued:** owner YouTube G3 recorded 2026-12-15 in terminal (en 12:30, hi 18:30, te 20:30, mr 20:30 IST); /publish gates OK all four (synthetic true, MFK No); publish-queue add C0028 en,hi,te,mr (queued; the queue service uploads private with publishAt). Instagram launchd jobs te 20:00, mr 20:15, hi 20:45, en 21:00 IST. Next: confirm video IDs/publishAt after the queue uploads (`publish-queue list`, `doctor`); pinned comments and Related-video links manual in Studio.**
- **Current status 2026-12-15 IST — C0028 (Episode 26) Instagram scheduled; YouTube awaiting G3:** owner G3 recorded 2026-12-15 00:04 for Instagram only (te 20:00, mr 20:15, hi 20:45, en 21:00 IST). /publish: gates OK all four (video/meta hashes te 169107795b63/e4d4b15362cc, mr 3ea31460b4d7/9f2dcb6d9d6c, hi 3333a75254ca/5a60f8ba47d8, en c5d40e2120b9/3498bb9227cb); launchd jobs com.shortsstudio.ig.C0028-{te,mr,hi,en} installed for 2026-12-15 (Mac must be on). YouTube blocked: no gate:publish:youtube; proposed en 12:30, hi 18:30, te 20:30, mr 20:30 IST. Next: owner YouTube G3, then /publish (publish-queue add).**
- **Current status 2026-12-15 IST — C0028 (Episode 26, King Meets Vasishtha) packaging done, awaiting G3:** publish.json en/hi/te/mr by the packager (C0027 keys; synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana; cites VR 1.52.1–23, verse on screen 1.52.13; question "What was the speckled cow's name?", answer Shabala 1.52.21; next card "Shabala's Feast" Ep 27). Titles shortened to ≤60 chars, title lint 98 all four (first draft 80, too long): en "Vasishtha Invites Vishvamitra's Army | Ramayana Ep 26", hi "वसिष्ठ ने विश्वामित्र की सेना को न्योता दिया | रामायण भाग 26", te "విశ్వామిత్రుడు, వసిష్ఠుడు: సేనకు ఆహ్వానం | రామాయణం భాగం 26", mr "वसिष्ठांचे आमंत्रण: विश्वामित्रांचे सैन्य | रामायण भाग 26" (thumb THE WISH COW). Promo applied; package-lint pass all four; IG 901–978 chars, 5 hashtags; YT desc ≤1,790. te/mr (and hi verse wording) need native review. Proposed IST 2026-12-15: YouTube en 12:30, hi 18:30, te 20:30, mr 20:30 (pipeline schedule); Instagram rotation Ep 26: te 20:00, mr 20:15, hi 20:45, en 21:00. Next: owner G3 per platform in their terminal, then /publish (queue).**
- **Current status 2026-12-15 IST — C0028 (Episode 26, King Meets Vasishtha) G2 approved by the owner in their terminal for en,hi,te,mr; all warnings waived ("owner G2: warnings accepted"): en c5d40e21… QA #311, hi 3333a752… #321, te 16910779… #322, mr 3ea31460… #324. Next: packaging (packager publish.json, title lint, promo, package-lint, IG rotation slot) → G3 in a fresh session.**
- **Current status 2026-12-15 IST — C0028 (Episode 26, King Meets Vasishtha) production done, awaiting owner G2:** voice en (Kokoro af_heart), hi/te/mr (maya2:Malini); hi scenes 1-2 regenerated (speaker_consistency FAIL #312 -> pass). Scene 5 list was slow in every Maya take (comma pauses); owner approved a trim 2026-12-14 (scriptwriter: allies and grandsons dropped, list without commas, hi/te/mr only) and re-recorded G1 for hi,te,mr in the terminal (hi 29878606…, te 69a3f52d…, mr 625599df…); scene 5 re-voiced (mr one extra retake 5.04 s). Images en reused by hi/te/mr; klein 09 seed 23 with still 00 as second reference (second deer, king upright) accepted; klein 08 rejected, original kept; originals content/C0028/img/orig/. rig.json 9 shots (camera pushes, flame flicker 00/09, verse scene 5 static), rig-qa pass. Final renders en 53.43 (#311), hi 54.40 (#321), te 55.37 (#322), mr 56.87 s (#324); all WARN (lint_hook all; music_under_speech en/hi/mr; duration_target te/mr; narration_asr te/mr warn-only), speaker_consistency pass all. Reviewer G2 content/C0028/review_g2.md (no blocking visual; scene-5 vignette still shows allied kings, no longer named). Old takes in <lang>/audio_bad/ (uncommitted). Next: owner G2 (watch mp4s in Finder; waivers + gate:final in their terminal), then packaging -> G3 in a fresh session.
- **Current status 2026-12-14 IST — C0028 (Episode 26, VR 1.52.1–23 "King Meets Vasishtha") G1 recorded by the owner in their terminal for en,hi,te,mr.** Scripts: 10 scenes (scene 6 verse card 1.52.13), lint WARN hook only; est en 54.9, hi 53.4, te 52.6, mr 54.5 s; reviewer story QA en 86/hi 84/te 80/mr 80, no blocking (content/C0028/review.md), fixes applied; question "What was the speckled cow's name?" (Shabala, 1.52.21); कामधुक kept in hi/mr (owner approved as written); next card "Shabala's Feast" (1.53.1–2); new tokens shabala, vasishtha_ashram. Risky image scenes: 5 and 4 (vignettes), 10 (cow + three figures), 1 (army line). Next: production in a fresh session (voice en,hi,te,mr → images en → rig.json + rig-qa → render → qa → reviewer G2).
- **Current status 2026-12-09 IST — C0027 (Episode 25) G3 recorded by the owner in their terminal for youtube and instagram (en,hi,te,mr), Fri 2026-12-11 IST: YouTube hi 12:30, te 12:30, mr 18:30, en 20:30; Instagram mr 20:00, hi 20:30, en 20:45, te 21:00. Next: /publish (manual) in a fresh session: gates check, then publish-queue add (no manual queue run).**
- **Current status 2026-12-09 IST — C0027 (Episode 25) packaging done, awaiting G3:** publish.json en/hi/te/mr by the packager (question "Who was Vishvamitra's father?", answer Gadhi 1.51.19; next card "King Meets Vasishtha"); en title "Shatananda Reveals Vishvamitra's Past | Ramayana Ep 25" (title lint 98, thumb ONCE A KING; first draft scored 80 for repeating the thumb), hi/te/mr titles localized to match; promo applied; package-lint pass all four; te/mr need native review (next-card wording, te verse transliteration). Proposed Fri 2026-12-11 IST: YouTube hi 12:30, te 12:30, mr 18:30, en 20:30 (pipeline schedule); Instagram rotation ep 25: mr 20:00, hi 20:30, en 20:45, te 21:00. Next: owner G3 per platform in their terminal, then /publish (queue).
- **Current status 2026-12-09 IST — /publish: C0025-te (Episode 23 te) uploaded to YouTube by the queue service at 17:19 IST, private with publishAt 2026-12-09T20:30+05:30 (verified by read-back), id 1FgfxzTD2rE, https://www.youtube.com/shorts/1FgfxzTD2rE.** It had been capped since the cap change because the queue service (running since 2026-12-08 12:32) still held DEFAULT_CAP 5; the owner ran `pipeline service restart queue` 2026-12-09 ~17:19 and the restarted service loaded cap 6. Lesson: after changing queue code, restart the service with `pipeline service restart queue`. C0026-en (YouTube, 2026-12-10 20:30) stays queued under the cap and uploads when a 24 h slot frees.
- **Current status 2026-12-09 IST — C0027 (Episode 25, Ahalya's Son) G2 approved by the owner in chat 2026-12-09 ("approved all, warnings waived"); waivers (all-warnings, en/hi/te/mr) and gate:final recorded by the owner in their terminal 2026-12-09 17:46 IST (QA #307 en, #308 hi, #309 te, #310 mr; mp4 sha256 en d41f2aec…, hi 3dca534b…, te 95f4e0b0…, mr 6511dc06…); next: packaging (packager, promo, package-lint, IG rotation slot) → G3 in a fresh session.**
- **Current status 2026-12-09 IST — C0027 (Episode 25, Ahalya's Son) production done, awaiting G2; next: owner G2 (watch the four mp4s, record waivers + gate:final in their terminal), then packaging → G3 in a fresh session:** voice en (Kokoro af_heart) and hi/te/mr (maya2:Malini), narration 49.4/52.5/52.7/52.0 s; no reference-sheet tool exists, character-bible prompts used (as C0026). Images seeds 27001–27010 (en, reused by hi/te/mr). FLUX.2 klein edits (q8, 4 steps, --low-ram; originals `content/C0027/img/orig/`, logs `data/C0027_klein*.log`): 09 round 1 seed 23 (stray figures removed); 02 seed 23 (Ahalya offers fruit to Rama in vignette); 00 round 2 seed 37 with still 09 as a second reference image (Lakshmana added, stray figures removed; round 1 left a grey rectangle); 08 round 2 seed 37 (bust faces drawn; '12 %' text and brown strip removed; the four-king column could not be built by klein, so two busts above the king stand for Kusha's line); 03 edit rejected (palms joined on the wrong figure), original kept. Lesson: klein can add a figure when given a second image showing it. rig.json 9 shots (slow camera pushes; altar flame flicker 00/09; verse scene 4 static), rig-qa pass. Renders en 52.83, hi 55.87, te 56.10, mr 55.40 s; QA all WARN (#307 en, #308 hi, #309 te, #310 mr), speaker_consistency pass. Reviewer G2 `content/C0027/review_g2.md`: nothing blocking; near_duplicates 00/09 accepted as the loop anchor; verse-card stroke was the draw-in mark (clean when drawn); waive lint_hook, near_duplicates, chalk_density, safe_zones (all), duration_target (hi/te/mr), music_under_speech (en), speech_rate (hi), narration_asr (hi/te/mr). te/mr unreviewed-language.
- **Current status 2026-12-09 IST — C0027 (Episode 25, Ahalya's Son, VR 1.51.1–28) G1 approved by the owner 2026-12-09 from their shell (en b9b35aac…, hi 94450af6…, te 2ac7eac0…, mr 7ad2a66b…); next: production (reference sheets for the new tokens → voice → images → rig → render → QA → G2) in a fresh session:** created C0027 (en, hi, te, mr; engine v3); analytics refreshed 2026-12-09 and insights (A1 partly, 45–55 s rule wins; A2 directional n=67; A3 anecdote n=1). Research `content/C0027/research/report.md` (sarga 51, 28 verses; sa.wikisource + valmikiramayan.net; 1.51.6 देवेन/दैवेन variant narrated neutrally as "the old wrong"; lineage Kusha→Kushanabha→Gadhi→Vishvamitra, said "of Kusha's line"); verse card 1.51.11 (Renuka/Bhargava, named Jamadagni); closing question "Who was Vishvamitra's father?" (answer Gadhi in s9); next card "King Meets Vasishtha" (1.52). Visual plan: new tokens `vishvamitra_king`, `gadhi`, `kusha_king` in `profiles/characters/ramayana.json` (reference sheets still to make); seeds 27001–27010; likely klein edits 1, 7, 8, 9, 10. Story QA `content/C0027/review.md` (en 84, hi 82, te 76, mr 74; no blockers); optional fixes 1–6 and 8 applied, 7 skipped (keeps answered recall question, A2). Lint WARN only (hook advisory); est en 53.61, hi 53.17, te 52.87, mr 54.3 s. te/mr unreviewed-language.
- **Current status 2026-12-08 IST — C0026 (Episode 24) /publish run by the owner:** all 8 `--check-gates-only` passed (hashes en 56cbad7c12e9/32693fa00c45, hi d374543ee0ae/a1dd73776682, te 800a8a460a95/495319d71f22, mr 627c798d1bce/5c4d6bf730f3; synthetic/is_ai_generated true, MFK false). YouTube queued via `publish-queue add` for 2026-12-10 IST (hi 12:30, te 12:30, mr 18:30, en 20:30); queue service uploads (C0025 te/mr/en still waiting on daily cap). Instagram launchd jobs installed for 2026-12-10 (hi 20:15, en 20:30, te 20:45, mr 21:00); Mac must be on. Video IDs/URLs to be recorded after upload.
- **Current status 2026-12-08 IST — C0026 (Episode 24, King Janaka) G3 approved by the owner 2026-12-08 from their terminal for YouTube and Instagram (en, hi, te, mr); next: owner-run `/publish` (publish-queue add):** packager wrote publish.json en/hi/te/mr (titles "King Janaka Meets Rama: Whose Sons? | Ramayana Ep 24" and native hi/te/mr equivalents; title lint 94 all); promo applied; package-lint pass; IG 887–998 chars, 5 hashtags; YT desc ≤1,866. Times 2026-12-10 IST: YouTube hi 12:30, te 12:30, mr 18:30, en 20:30; Instagram (Ep 24 rotation) hi 20:15, en 20:30, te 20:45, mr 21:00. schedule.json files still carry the stale Dec 8/9 slots; G3 records hold the Dec 10 times. te/mr metadata unreviewed by a native speaker. `content/C0026/hi/audio_bad/` (old hi narration) left uncommitted.
- **Current status 2026-12-08 IST — C0026 (Episode 24, King Janaka) production done; G2 approved by the owner 2026-12-08 (waivers and gate:final recorded in their terminal: en 56cbad7c… QA #302, hi d374543e… #306, te 800a8a46… #304, mr 627c798d… #305; all warnings waived); next: packaging → G3 in a fresh session:** voice en/hi/te/mr (Maya 2 Malini hi/te/mr); images en reused by hi/te/mr. Reviewer flagged stills; checked against the visual plan (04 seated sages, 08 sun+moon, 09 vignettes were intended). FLUX.2 klein edits (q8, 4 steps, --low-ram; originals `content/C0026/img/orig/`, log `data/C0026_klein.log`): 05 (stray figures/carts removed, god-lights kept), 06 (princes' faces hatched), 09 (great bow added, fallen rakshasa as dark shadow) round 1; 00 round 2 seed 37 (lamp and pillar figure removed; two small grey figures beside the sage remain, accepted). rig.json 10 shots (camera pushes; altar-flame flicker 00/05/10; verse scene 7 static), rig-qa pass. Renders en 54.1, hi 54.23, te 56.8, mr 55.27 s; QA all WARN (#302 en, #306 hi, #304 te, #305 mr). hi first FAILED speaker_consistency (#303, scene 1 pitch 267 Hz vs 170 median); scene-1 narration regenerated, passes. Reviewer G2 `content/C0026/review_g2.md`: nothing blocking; waive safe_zones, chalk_density, lint_hook (all), duration_target (te, mr), music_under_speech (en, hi; optional music −2 dB en), narration_asr (te/mr). Next: packaging (packager, promo, package-lint, IG rotation slot) → G3.
- **Current status 2026-12-08 IST — C0026 (Episode 24, King Janaka, VR 1.50.1–25) G1 approved by the owner 2026-12-08 from their shell (en a79d95a1…, hi 488c45ba…, te 42b88636…, mr da6f07d7…); next: production (voice → images → rig → render → QA → G2) in a fresh session:** created C0026 (en, hi, te, mr; engine v3); insights refreshed 2026-12-08 12:41 (snapshot 2.4 h old): A1 partly (45–55 s rule wins), A2, A3 (anecdote). Research `content/C0026/research/report.md` (sarga 50, 25 verses; sa.wikisource + valmikiramayan.net); hook "Sita's father" borrows 1.66.13–15 (disclosed); gait elephant only (sources differ on lion; verse card 1.50.18cd–ef omits that pada); cliff Shatananda = Ahalya's son (1.51.1–4); closing question "Which twin gods did they resemble?" (Ashvins, s8); next card "Ahalya's Son" (1.51). Visual plan by creative-director: new tokens `janaka`, `shatananda`, `mithila_yajna_pavilion` in `profiles/characters/ramayana.json`; seeds 26001–26011; likely klein edits 1, 4, 7, 10, 11. Story QA `content/C0026/review.md` (en 85, hi 83, te 77, mr 77; no blockers); optional fixes 1, 3–6 applied, 2 skipped (en hook would be 3.57 s). Lint WARN only (hook advisory; mr 55.07 s est); est en 54.89, hi 54.27, te 54.83, mr 55.07 s. te/mr unreviewed-language.
- **Current status 2026-12-08 IST — C0025 (Episode 23) /publish run:** check-gates-only OK for all 8 (YouTube + Instagram, Dec 9 times). Instagram launchd jobs installed: hi 20:00, en 20:15, te 20:30, mr 20:45 IST (logs `data/logs/ig-C0025-*.log`). YouTube queued hi/te/mr/en; daily cap 5 let only hi through. **Duplicate hi upload:** a manual `publish-queue run --once` ran at the same moment as the `com.shortsstudio.queue` service, so C0025-hi went up twice (zH1BSJzbPVg 12:33:14 and X5N7V91si9s 12:33:22, both private, publishAt 2026-12-09 12:30 IST); `doctor` does not flag it. Owner deleted X5N7V91si9s in YouTube Studio 2026-12-08 (reported in chat) (no pipeline delete command; published.json not hand-edited). Lesson: never run `publish-queue run` by hand while the queue service is loaded; `add` only. te (12:30), mr (18:30) and en (20:30) wait in the queue for cap slots (Ep22 uploads at ~10:16 Dec 8 leave the 24 h window around 10:16 Dec 9), so the Mac must be on from about 10:15 IST Dec 9. Pinned comments and Related-video links are manual in Studio.
- **Current status 2026-12-08 IST — C0025 (Episode 23, Ahalya Freed) packaging done; G3 approved by the owner 2026-12-08 from their shell for 2026-12-09, both platforms (YouTube hi/te 12:30, mr 18:30, en 20:30; Instagram hi 20:00, en 20:15, te 20:30, mr 20:45 IST); next: /publish (owner-run):** publish.json en/hi/te/mr by packager (C0024 keys; synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana; cites VR 1.49.1–22, verse on screen 1.49.17; pinned_comment and IG caption open with the question, line 2 "Ep 23"; plain "ram's testicles" wording kept per no-softening); title lint 94 all four (mobile cut keeps "Ahalya"); promo applied (te/mr need native review); package-lint pass all four. Proposed IST 2026-12-09: YouTube hi/te 12:30, mr 18:30, en 20:30; Instagram rotation Ep23 hi 20:00, en 20:15, te 20:30, mr 20:45. Note: schedule.json for en/mr still holds 2026-12-08 slots, so G3 must pass explicit `--at`. Next: owner G3 per platform, then /publish.
- **Current status 2026-12-08 IST — C0025 (Episode 23, Ahalya Freed) production done; G2 approved by the owner 2026-12-08 (chat "approved"; waivers and gate:final recorded by the owner in the terminal: en 3dd18fcf… QA #297, hi 421500d3… #298, te 13e371b8… #299, mr ca116881… #301; all warnings waived); next: packaging → G3 in a fresh session:** voice en/hi/te/mr (Maya 2 Malini for hi/te/mr); images en reused by hi/te/mr. Reviewer flagged stills 00/01/08/09/10; FLUX.2 klein edits (q8, 4 steps, low-RAM; originals in `content/C0025/img/orig/`, logs `data/C0025_klein*.log`): 01 and 10 round 1, 08 round 3 seed 61, 00 round 3 seed 37 (Rama alone kneeling; klein could not add Lakshmana in 4 tries; narration names only Rama), 09 original kept (edit drifted style). rig.json 10 shots (camera pushes, aura glow on 00; verse scene 7 static), rig-qa pass. Renders en 53.8, hi 55.83, te 54.23, mr 53.77 s; QA all WARN (#297 en, #298 hi, #299 te, #301 mr). mr first FAILED speaker_consistency (scene 9 pitch 115–121 Hz vs 184 median); scene 9 narration regenerated (`takes` does not support Maya 2) and passes. Reviewer G2 `content/C0025/review_g2.md`: nothing blocking; waive safe_zones + lint_hook (all), duration_target (hi); optional music −1.5–2 dB en/hi/mr; owner by-ear te sc4/11, mr sc7/10. Disk/memory incident: swap full during klein; dev caches cleared (~4 GB), klein switched to `--low-ram`. Next: packaging (packager, promo, package-lint, IG rotation slot) → G3.
- **Current status 2026-12-08 IST — C0025 (Episode 23, Ahalya Freed, VR 1.49.1–22) G1 approved by the owner 2026-12-08 from their shell (en 7e197865…, hi 5c59cc0a…, te a7541675…, mr 6220fb44…); next: production (voice → images → rig → render → QA → G2):** created C0025 (en, hi, te, mr; engine v3); analytics refreshed 2026-12-08 10:17, insights A1 partly (45–55 s rule wins), A2, A3 (anecdote). Research `content/C0025/research/report.md` (sarga 49 has 22 verses); told as written: Indra restored with a ram's testicles at Agni's word by the ancestors (1.49.8, plain word in all four languages), Ahalya unseen until Rama's sight (no stone), both princes touch her feet, flower rain and drums, Gautama with Ahalya again (no arrival narrated, 1.49.21–22). Next card "King Janaka" (1.50.1–8). Visuals seeds 25001–25011, verse card 1.49.17, no new tokens (ancestors as orbs); likely klein edits 1, 3, 6, 7, 9, 10, 11. Story QA `content/C0025/review.md` (en 86, hi 80, te 76, mr 77; no blockers); optional fixes 2–7 applied. Lint WARN only (hook advisory); est en 53.39, hi 54.59, te 55.0, mr 53.75 s. te/mr unreviewed-language. Next: production in a fresh session.
- **Current status 2026-12-08 IST — C0024 (Episode 22) published (scheduled) for Dec 8:** publish.json en/hi/te/mr by packager (synthetic true, is_ai_generated true, MFK No, playlist Valmiki Ramayana, pinned_comment with the question); title lint 94 for all four (search-first "Ahalya" titles, mobile cut keeps subject); promo applied (te/mr needs native review); package-lint pass all four. Proposed slots IST: YouTube en 20:30, hi 12:30, te 12:30, mr 18:30; Instagram rotation Ep22 en 20:00, te 20:15, mr 20:30, hi 21:00; Sources cite 1.48.8–33 (sarga ends at 33). G3 first approved for 2026-12-09, then at the owner's request withdrawn (nothing uploaded; queue items removed, IG jobs cancelled) and re-approved by the owner 2026-12-08 for 2026-12-08: YouTube hi/te 12:30, mr 18:30, en 20:30; Instagram en 20:00, te 20:15, mr 20:30, hi 21:00 IST. /publish 2026-12-08: gates OK all 8; IG launchd jobs installed; YouTube: hi U_vm92-frm0 (timed-out upload had landed; adopted by `doctor --fix`, publishAt 12:30 IST), te yG69WnFl6XQ (12:30), mr 2rlRy0dPYgo (18:30), en SntBl-Cdhsk (20:30), all private with publishAt, doctor 0 attention. Pinned comments and Related-video links are manual in Studio.
- **Current status 2026-12-08 IST — C0024 (Episode 22) production done, awaiting G2:** voice en (Kokoro af_heart) and hi/te/mr (maya2:Malini); images seeds 24001–24011; FLUX.2 klein edits (cached `mflux-community/flux2-klein-4b-mflux-q8`, seed 23, originals in `content/C0024/img/orig/`, two rounds): 03 distant Gautama + chalk river, 04 gold sage outline + joined hands, 05 chalk door frame + laughing Indra, 06 extra Ahalya removed + gate + blazing outline + gap between sages, 07 smoke wisp, 09 reclining woman → ash outline, 10 woman → ash outline + creepers; edited raws synced to hi/te/mr. rig.json 10 shots: head nods tried twice (hand-placed, then mask-fitted) and dropped for torn strokes at veils/beards; motion is camera pushes on every shot plus glows (02 fire, 04 gold outline, 06 blaze, 07 orb, 09 far glow); rig-qa pass, no waivers. Render + QA: en 55.33 s #293, hi 56.07 s #294, te 56.7 s #295, mr 55.9 s #296, all WARN (lint_hook, duration_target, safe_zones from artwork in scenes 7/10, en/hi music_under_speech ~11.5 dB, te/mr narration_asr warn-only). Reviewer G2 in `content/C0024/review_g2.md` (en 84, hi 82, te 80, mr 80; no content blockers; safe_zones needs waiver). te/mr unreviewed-language. G2 approved 2026-12-08 by the owner in chat ("approved": all warnings waived, incl. duration_target, safe_zones, music_under_speech, narration_asr, lint_hook; no puppet nods accepted); waivers and gate:final recorded by the owner from their shell 2026-12-08 (en 882ab23c…, hi 6520f1d0…, te 28d10800…, mr 1b6c652b…). Next: packaging (packager → promo → package-lint → schedule) → G3.
- **Current status 2026-12-07 IST — C0024 (Episode 22, Ahalya's Curse, VR 1.47.11–1.48.33) G1 approved by the owner in chat 2026-12-07 ("approved"); gate recorded by the owner from their shell 2026-12-07 (en 7ac6a0bd…, hi a89235f1…, te ef69de72…, mr c98ef08e…); next: production (voice → images → rig → render → QA → G2):** all published posts through C0023 verified live on both platforms (fresh analytics 2026-12-07 21:40; 97 YouTube, 94 Instagram). Created C0024 (en, hi, te, mr; engine v3); insights refreshed (A1 partly, 45–55 s rule wins; A2; A3; all anecdote). Research `content/C0024/research/report.md` (vulgate; sarga 48 has 33 verses); told as written: Ahalya recognises Indra and consents (1.48.19, "दुर्मेधा" once), Indra's curse as "lost his manhood", Ahalya unseen in ash (no stone); Indra's motive and the ram story held for Ep23. Next card "Ahalya Freed" (1.49.11–17). Visual plan seeds 24001–24011, new tokens {gautama} {indra_gautama_form} {ahalya} {ahalya_ash_outline} {empty_hermitage}; scene 9 verse card 1.48.30; scenes 1/4/6/7 likely klein edits (gold edge). Story QA `content/C0024/review.md` (en 84, hi 76, te 74, mr 74); blocking 1–5 and optional 6–8, 10 applied, no colon fragments. Lint WARN only (hook advisory); est en 54.80, hi 54.92, te 55.00, mr 54.91 s. te/mr unreviewed-language.
- **Current status 2026-12-02 IST — C0023 (Episode 21) production done, awaiting G2:** voice en (Kokoro af_heart) and hi/te/mr (maya2:Malini); images seeds 23001–23011 with FLUX.2 klein edits (seed 23, originals in `content/C0023/img/orig/`): 03 stray '25%' text removed, 05 Diti's sleep reversed (head where feet should be) plus noon sun, 09 tiny stray figure removed; edited raws synced to hi/te/mr. rig.json 10 shots (head nods Diti 00/08/10, Kashyapa 01/02; glows on the Indra orb, seed of light and seven sparks), rig-qa pass with no waivers (nods in 02-Diti/03/04 dropped for torn strokes). Render + QA: en 54.6 s #289, hi 55.6 s #290, te 53.5 s #291, mr 55.9 s #292, all WARN (lint_hook, safe_zones; en music_under_speech 11.8 dB; hi/mr duration_target; te/mr narration_asr warn-only). Reviewer G2 in `content/C0023/review_g2.md`: no blocking fixes. te/mr unreviewed-language.
- **Current status 2026-12-02 IST — C0023 (Episode 21, Diti's Vow, VR 1.46.1–23 + 1.47.1–8) G1 approved by the owner in chat 2026-12-02 ("approved"); gate recorded by the owner from their shell 2026-12-02 00:12 (en 48d3d7db…, hi 23d82481…, te 984df47e…, mr 90d1b89b…):** created C0023 (en, hi, te, mr; engine v3); snapshot 3.8 h old so no analytics pull, insights refreshed, A1 (partly; 45–55 s rule wins), A2, A3 applied (anecdote). Research `content/C0023/research/report.md` (vulgate, no CE check); sarga 47 opening used for the payoff, so Next card is "Ahalya's Ashram" (1.47.11–22, 1.48.9–12). Visual plan seeds 23001–23011, new tokens {diti} {kashyapa} {indra_orb} {maruts_ribbons} {seed_light} in profiles/characters/ramayana.json; cutting drawn as light only; scene 8 verse card 1.46.20. Story QA `content/C0023/review.md` (en 88, hi 82, te 74, mr 78); items 1–7 applied. Lint WARN only (hook advisory); est en 53.97, hi 53.94, te 54.50, mr 54.91 s. te/mr unreviewed-language.
- **Current status 2026-12-01 IST — C0022 (Episode 20) production done, awaiting G2:** voice en/hi/te/mr (Kokoro af_heart en, maya2:Malini hi/te/mr); images seeds 22001–22010 with FLUX.2 klein edits (seed 23, originals in `content/C0022/img/orig/`): 02 one serpent around Mandara, 03 stray figures removed and grey mushroom cloud turned to fire-smoke, 04/05 Shiva as the rudra_symbol featureless shadow (kneeling figure removed in 04), 08 figure removed from the nectar vessel; edited raws synced to hi/te/mr. rig.json 9 shots (head nods for Vishvamitra 01 and Shiva 04/05, glow flicker, camera pushes), rig-qa pass with one verified waiver (01 hair stroke). te scene 8 re-voiced after a speaker_consistency fail (pitch outlier; `takes` does not support Maya 2, so the files were deleted and re-voiced; old take in `te/audio_prev/`). QA WARN all: lint_hook, safe_zones (all), music_under_speech (en), narration_asr (hi, mr), duration_target (hi 56.30, te 56.63), speech_rate (te). Reviewer G2 `content/C0022/review_g2.md`: no blocking fixes; scene 4 smoke outline still mushroom-like (owner call).
- **Current status 2026-12-01 IST — C0022 (Episode 20, The Churning, VR 1.45.15–45) G1 approved (owner terminal; hashes en 5dd6c83d…, hi 6b69298d…, te 61648fae…, mr 495f11a1…):** created C0022 (en, hi, te, mr; engine v3); analytics refresh first hung on a YouTube OAuth re-login (owner signed in), then insights rerun on a fresh snapshot, actions A1 (partly; 45–55 s rule wins), A2, A3 applied (anecdote). Research `content/C0022/research/report.md` (vulgate, no CE check; Next card from 1.46.1–3, Diti's Vow). Left out as not in sarga 45: Nilakantha, Mohini as a woman, Lakshmi, moon, Airavata, Kamadhenu; cut for time: Dhanvantari, apsaras, Uchchaihshravas, Kaustubha. Visual plan: seeds 22001–22010, Vishnu as conch-and-discus emblem, asuras as red-brown orbs, scene 8 verse card 1.45.38. Story QA `content/C0022/review.md` (en 88, hi 84, te 74, mr 77); must-fix 1–3 and 5–6 applied. Lint WARN only (hook advisory); est en 51.82, hi 53.86, te 52.56, mr 52.34 s. te/mr unreviewed-language.
- **Current status 2026-12-01 IST — C0021 (Episode 19, Bhagirathi, VR 1.44.1–23) G1 approved (hashes en 5c14abe3…, hi c5746b63…, te 209c97e0…, mr fdf6bdaf…):** created C0021 (en, hi, te, mr; engine v3); insights rerun (snapshot 5.5 h old), actions A1–A4 applied (anecdote). Research `content/C0021/research/report.md` (vulgate, no CE check). Visual plan by creative-director (no Shiva; Brahma lotus emblem; seeds 21001–21010). Story QA `content/C0021/review.md` (en 86, hi 84, te 72, mr 76); fixes 1–4, 6 applied (te hook keeps no Brahma: over 3.0 s otherwise). Lint WARN only (hook advisory); est en 52.23, hi 53.37, te 53.57, mr 53.01 s. te/mr unreviewed-language.
- **Current status 2026-11-30 IST — C0020 (Episode 18, The Descent of Ganga, VR 1.43.1–41) ready for G1:**
  - Created C0020 (en, hi, te, mr; engine v3). Insights run (snapshot 1.5 h old); carry-forward actions A1–A4 applied (all anecdote).
  - Research `content/C0020/research/report.md` (vulgate sarga 43; no CE/Goldman check). Scripts en/hi/te/mr: lint WARN only (hook 2.6–2.8 s > 2.2 s advisory), est en 51.07, hi 51.73, te 51.72, mr 51.52 s. Story QA `content/C0020/review.md` (en 90, hi 85, te 82, mr 84); fixes 1–8 applied. New character token `jahnu` in `profiles/characters/ramayana.json`. te/mr unreviewed-language.
  - G1 recorded by the owner from their shell (chat approval) for en/hi/te/mr; hashes en 51956f25…, hi f79b6f30…, te f56fdd9b…, mr 70bdb5fb…. 
  - 2026-12-01 production: extra charioteer in stills 05/08 and a no-figure 03 led to visual/seed edits in all four script.json files and two owner G1 re-approvals (final hashes en ea01a4a2…, hi 821d45c5…, te 064f5e14…, mr 78dfbb50…). Shiva faces in 01/02/04 and still 05 fixed with FLUX.2 klein edits (01/04 masked composites; originals in `content/C0020/img/orig/`), edited raws copied to hi/te/mr. rig.json 9 shots, rig-qa pass. Renders en 50.0, hi 54.47, te 55.03 (duration_target warn), mr 51.37 s; QA WARN #267–270 (lint_hook, music_under_speech, safe_zones, narration_asr). Known still flaws: 05 horses on opposite sides of the cart, faint wrist lines on Shiva in 04, no crescent in 03, 00 cascade lands on the peak. G2 recorded by the owner 2026-12-01 with all warnings waived (review `content/C0020/review_g2.md`). Next: packaging → G3. C0019 (Ep17) still needs scene 1 regeneration, image sync, rig QA, rerender and QA before G2 (voices were redone 2026-11-30 after its G1).
- **Current status 2026-11-28 12:30 IST — opening still rejected; replacement prompt awaits fresh G1:**
  - Owner recorded G1 for en/hi/te/mr at 12:23 IST for the prior prompt hashes. The English image run then regenerated scenes 1, 7–9 and 11, completing at about 12:30.
  - Visual inspection rejects scene 1: the image has three human figures and three bowls, rather than one Bhagiratha and five bowls. Do not use this opening still. The other regenerated English stills have not been synchronized to other languages or rendered.
  - The scene-1 prompt has been revised to emphasize a solo full-length Bhagiratha, two joined hands overhead, and five clearly separated bowls in a single evenly spaced row. All four scripts pass lint (en 52.00 s, hi 51.26 s, te 49.71 s, mr 52.69 s), and visual parity passes. Current canonical hashes:
    - en: `3c00fece944a92bcd4303505f0d460594d7ff7fa4ec0422016b53a5b83c9b8f6`
    - hi: `7ee345114e3b7a8f8658a3c854b8226c5476884c971cf2a83f9403de422fb530`
    - te: `7576b5af4246dc01b312f6f04df42736d94537e704e4081195d01da613280dda`
    - mr: `87057dd0064e524cad06578cbf7edacf169cd5b584c212cb21e4f0c99161200a`
  - The 12:23 G1 records are now stale. Do not retry image generation, synchronize caches, or render until the owner records G1 for these hashes. After G1, regenerate and inspect scene 1; if it passes, refresh the shared raw/mask/depth caches, run rig QA, render and QA all four languages. Previous renders and QA reports are stale despite `pipeline status` listing them as done.
  - Marathi scene 9 is unchanged and still needs a native listen before any ASR waiver. Telugu and Marathi remain unreviewed-language. G2, waivers, G3, scheduling, and publishing remain owner-only.
  - Publishing queue snapshot from about 11:49 IST: YouTube had 12 waiting queue items (C0001-gu/te now, blocked by daily cap; C0016-en at 21:30, also cap-blocked; all five C0017 languages on Nov 29; C0018 en/hi/mr/te on Nov 30). C0016 te/mr/gu/hi were scheduled for Nov 28 at 18:30/19:00/19:30/20:30 IST; overview showed 61 live and 4 scheduled. Instagram had 14 local jobs: C0016 en/gu/hi/mr/te on Nov 28, C0017 all five languages on Nov 29, and C0018 en/hi/mr/te on Nov 30; overview showed 60 live and 0 DB-scheduled. C0019 was not queued on either platform.
  - C0014-en and C0014-hi were awaiting YouTube publish approval and were not in the queue. Do not publish or schedule C0019.
- **Historical status 2026-11-28 — revised G1 candidate ready; owner approval required before further image generation:**
  - Owner recorded G1 for en/hi/te/mr at 21:11 IST on 2026-11-27. All four voices were refreshed for those approved scripts.
  - English images for the changed scenes were regenerated. Scene 1 has five flames, but they are in bowls arcing above/around Bhagiratha's joined hands, not as the requested ground-level freestanding fires. Do not accept or share this still. Scenes 7–9 and 11 were also regenerated; several retain dense title/caption-zone detail, and the image model warned that prompts for three scenes hit its 512-token limit.
  - No new images were copied to hi/te/mr, no maps were synchronized, and no render or QA was run for these assets. Previous video QA reports (#249–#252) are stale for the revised narration/prompts. The pipeline status command still lists old render/QA stages as done; they do not represent the current candidate scripts and images.
  - Candidate prompts are finalized and `pipeline lint C0019` passes: en 52.00 s, hi 51.26 s, te 49.71 s, mr 52.69 s. Eleven scenes and visual parity across all four languages are verified. The opening prompt is now a low foreground arc of five ground bowls before Bhagiratha on a raised rock; revised scenes 7–9 and 11 keep symbolic light, embers and figures within the middle band.
  - Fresh canonical script hashes:
    - en: `89d4b1783adb7d76ed49f038c4c3741ac4184f48060a8128fba8538099df1397`
    - hi: `73173468604f2a936c9f2667631b6938fb80e0b168ba1c740d69ce8f574810ba`
    - te: `34aa5a5cb579dbce44a0f414d0cee4c273e952eceb991c96addd8bd08b443f17`
    - mr: `0d82d5ccfd2a546f415a3ea1294a4371e67a6d157224bf6b663aef13992888d1`
  - The earlier 21:11 G1 approval is stale for these hashes. The owner has now approved this exact revision in chat; the updated G1 record still needs to be written from the owner's shell before image generation. The rejected images have not been copied to hi/te/mr; no maps have been synchronized, and no new render or QA has run. Marathi scene 9 is unchanged and still needs a native listen before any ASR waiver. G2 and publishing remain owner-only.
  - **Next:** owner records G1 for the hashes above, then regenerate and inspect the art before cache sync, rig QA, rerender and QA.
- **Historical status 2026-11-27 21:11 IST — fresh G1 approved; production refresh starting:**
  - Owner recorded G1 for en/hi/te/mr against the current script hashes; all four lint checks pass. The previous voice, image and video assets predate the hook/Telugu narration and visual-prompt revisions and must be refreshed before G2.
  - No heavy lock is active and 122 GiB is available. Proceed sequentially: refresh voices, generate changed English images, synchronize shared caches/maps, pass rig QA, then render and QA all four languages.
  - Marathi scene 9 remains unchanged; a native listen is still required before any ASR waiver. Do not approve G2 or publish.
- **Historical status 2026-11-27 — C0019 automated and independent QA complete; candidate fixes in progress:**
  - The owner approved the four scripts for the freestanding-fire opening at 17:24:52 IST. The English still now shows five freestanding fire bowls and Bhagiratha with two joined arms; scene 0 of `rig.json` was aligned to the five bowls.
  - `rig-qa C0019 --lang en` passed all animated shots. The English opening mask/depth maps are fresh; the matching raw still, masks and depth maps were synchronized to hi/te/mr and verified against the same raw-image hash.
  - All four languages were rerendered sequentially. Automated video QA reports #249–#252 are WARN: hook duration exceeds the 2.2 s advisory in all languages; safe-zone warnings recur in scenes 1, 7, 8, 9 and 11. Telugu is 56.33 s (above the 55 s target, below the 60 s hard limit). Marathi scene 9 has an ASR warning (CER 0.24, length ratio 0.96); a native Marathi listen is still required. Telugu and Marathi remain unreviewed-language.
  - Independent review scored story/visual/audio as en 96/72/100, hi 91/72/100, te 78/72/90, mr 80/72/80. The corrected opening is confirmed. Findings: safe-zone/title/caption interactions in scenes 1, 7, 8, 9, 11; recheck verse-card legibility in scene 10; shorten hooks toward 2.2 s; bring Telugu under 55 s; obtain native Marathi listening for scene 9. Telugu/Marathi scores are not native sign-offs.
  - Script-only candidate revisions are complete: all hooks are at or below 2.2 s, Telugu estimates 49.71 s, and lint passes (en 52.00, hi 51.26, te 49.71, mr 52.69 s). The English hook scores 28/30 on the project rubric; the separate `hookscore.py` returns WEAK because its brevity model expects 9–24 words, so it is not being used to lengthen this short-form hook. Marathi scene 9 narration/TTS remains untouched pending native listening.
  - Visual prompt revisions are complete for scenes 1, 7–9, 10 and 11; the five-fire/two-arm opening and verse text/source are preserved. `pipeline lint C0019` passes in all four languages. The prior G1 records and all existing renders/QA reports are stale for these candidate scripts/prompts.
  - Current canonical G1 hashes:
    - en: `03599f72b46fbf5bebf500791923c90157466071339c35176d51bb7255aa3953`
    - hi: `d7d728d4e1860d21d6da048c0edbd909ddb287143f0ae9999f00cb26eb208a9b`
    - te: `62b514eb3aa7e751317ddef6dcc4c5e5337100f769df777732c2db8cbedda11f`
    - mr: `4163df8aa0f770b4fa21c97dbd4ac9e4e13b3b1da1c901dd4636241490aefacc`
  - Production must wait for fresh owner G1 approval. No warnings have been waived, G2 has not been approved, and packaging/G3/publishing have not started.
  - **Next:** present the revised scripts/prompts and learnings for owner G1 approval. After approval, refresh affected voices/images/maps, pass rig QA, rerender and rerun automated plus independent QA before preparing G2. Do not approve any gate or publish.
- **Historical status 2026-11-27 (superseded 17:24 IST) — C0019 opening still needed correction:**
  - Owner approved the side-profile composition at 17:19:43 IST. The 17:19:55 English generation produced five visible flames but four arms (two raised and a second pair holding the lower flames); reject this image.
  - No cache sync or render occurred. Hi/te/mr opening raw/mask/depth caches and all videos remain unchanged. The opening rig still has six flame elements.
  - Owner chose one more prompt change. Creative director placed five freestanding fire bowls in an open foreground arc around the raised rock, away from Bhagiratha's joined hands. The prompt is synchronized across en/hi/te/mr and keeps seed `19017`. The character reference is consistent; `pipeline lint C0019` passes with the existing hook-duration warnings.
  - Current canonical script hashes:
    - en: `e674c888f7b8db5c1eb542a4bf355a8c7443c753c0ff877b50fc5e4d4b61fd39`
    - hi: `473201010f705bce7ae619801b4f0cc586b98b71fa63d30eee3f1de871095f57`
    - te: `ddf04434f9d7255521f227cd42f1e683ce4eee2b0a7016774a9c765f90d6748d`
    - mr: `95b5ec82ba039d84686678a4c8140bd6a82291238e7975a86953e661fe8b99b8`
  - The 17:19 G1 approvals are stale for this prompt change. No image was generated for this revision; the English raw still remains rejected. Hi/te/mr opening raw/mask/depth caches and all videos remain unchanged. The opening rig still has six flame elements.
  - **Next:** owner reapproves; generate and inspect for exactly five flames and exactly two arms. If accepted, align the scene-0 rig, refresh hi/te/mr raw/mask/depth caches, rerun rig QA, then rerender and re-QA all four. Stop if the new art still fails.
  - The earlier reviewer findings still apply: safe-zone warnings are visually acceptable; Telugu is 56.33 s; hooks exceed the 2.2 s advisory; Marathi scene 9 requires native ear confirmation before ASR waiver. G2 and publish remain owner-only.
- **Status 2026-11-27 16:55 IST — C0019 updated G1 approved; opening image refresh pending:**
  - Owner reapproved all four updated scripts at 16:54:53 IST. Lint passes with hook advisories only; no heavy lock is active.
  - **Next:** rerun the English image step (only scene 1's prompt changed), refresh hi/te/mr opening-image, mask and depth caches, rerun rig QA, then rerender and re-QA all four languages.
  - The earlier reviewer findings still apply: safe-zone warnings are visually acceptable; Telugu is 56.33 s; hooks exceed the 2.2 s advisory; Marathi scene 9 requires native ear confirmation before ASR waiver. G2 and publish remain owner-only.
- **Status 2026-11-27 — C0019 visual fix prepared, awaiting owner G1 reapproval:**
  - Reviewer follow-up confirms safe-zone warnings in scenes 1, 7, 8, 9 and 11 do not obscure titles/captions; an owner waiver is appropriate. Marathi scene 9 ASR alone does not require regeneration; a native Marathi listener must confirm the line before waiver.
  - Creative director synchronized the revised scene-1 visual prompt across all four scripts. `pipeline lint C0019` passes (hook-duration advisories only); no image or video was regenerated.
  - All four prior G1 hashes are now stale. Current canonical hashes:
    - en: `43c477481facce9ec3fb4c673a7352b690f4ad903e7efe2f8a95020eec978941`
    - hi: `a825fbc37c574ce76c89a9b1d678914c1d116aa681c29cba5b0160b946bd89c2`
    - te: `fb0fdc61339ce3ca4adcf06148c6c6c35cd1f5f8eaaafc7d2877e04fe0251382`
    - mr: `492c61440e32723c95a7c7fe6c3c98013ed8a6df6e2780d85014c47e6f3bc2a`
  - The owner must reapprove the updated scripts before images or videos are regenerated; no approval records have been changed.
  - **Next:** owner runs `STUDIO_OWNER_APPROVED=C0019 .venv/bin/python -m pipeline approve C0019 script --langs en,hi,te,mr --channel chat --note "Approved Episode 17 scripts with corrected opening visual" --yes` from their shell. Then regenerate scene 1 through the pipeline, refresh the shared image caches and rerender/re-QA all languages. Present the G2 packet with remaining duration/hook/native-language waivers.
- **Status 2026-11-27 — C0019 independent G2 review returned:**
  - Reviewer scored storytelling 92/100, visual coherence 72/100, audio/narration 90/100 for en/hi and 80/100 pending native ear review for te/mr. It found no story or quote accuracy issue.
  - Must-fix: opening scene 1 shows six flames although the approved prompt asks for five. Creative director is regenerating only this still and syncing the shared image cache; no video rerender has started.
  - Owner review/waiver items: safe-zone warnings in scenes 1, 7, 8, 9, 11; Telugu duration 56.33 s; hook advisories in all languages; Marathi scene 9 ASR and te/mr native-language review. The Telugu and Marathi warnings must not be presented as native-speaker sign-offs.
  - If the visual prompt changes, its English G1 hash will need owner reapproval before rerender/G2. Do not approve G1/G2 or publish.
- **Status 2026-11-27 16:47 IST — C0019 automated video QA complete:**
  - QA reports #245–#248 are WARN for en/hi/te/mr. Automated speaker consistency passes all four. Safe-zone warnings recur in scenes 1, 7, 8, 9 and 11; hook timing is advisory (>2.2 s, all under the 3.0 s limit).
  - Telugu is 56.33 s (outside the 35–55 s target, below the 60 s hard limit). Marathi ASR warns on scene 9; Telugu/Marathi remain unreviewed-language. English/Hindi/Marathi durations are 52.6/52.8/53.07 s.
  - Independent reviewer is checking the videos and QA artifacts. Opening art's six-flame mismatch remains noted.
  - **Next:** apply any required visual/audio fixes, rerun affected QA, then prepare the G2 bundle for owner review. Do not approve G2 or publish.
- **Status 2026-11-27 16:46 IST — C0019 renders complete:**
  - All four videos (en/hi/te/mr) have rendered; `pipeline progress` reports all production steps complete.
  - **Next:** run automated video QA per language, then independent Visual/Audio QA. Fix any blockers and stop at G2 for owner review.
  - The opening art's six-flame discrepancy remains noted for review; do not approve G2 or publish without the owner.
- **Status 2026-11-27 16:43 IST — C0019 rendering:**
  - English, Hindi, and Telugu renders are complete. Marathi is next; pipeline estimates about 1.5 minutes to complete the remaining render.
  - Images and rig QA are complete; the three animated flame shots passed. Continue one language at a time.
  - **Next:** render mr, run automated QA and independent Visual/Audio QA for all four languages, then stop at G2.
- **Status 2026-11-27 16:38 IST — C0019 rendering:**
  - English and Hindi renders completed. Telugu render is next; pipeline estimates about 3 minutes total remaining for te/mr.
  - Images and rig QA are complete; the three animated flame shots passed. Continue one language at a time.
  - **Next:** render te, then mr; run automated QA and independent Visual/Audio QA for all four languages; stop at G2.
- **Status 2026-11-27 16:33 IST — C0019 images and rig QA complete:**
  - Shared English images finished at 16:29; ten illustrated scenes plus the verse card are ready. The G1-approved script files remain unchanged.
  - Added `content/C0019/rig.json`: transitions for all illustrated scenes, subtle flame motion in scenes 1, 4 and 6, with the verse card kept still. `rig-qa C0019 --lang en` passed all animated shots (0, 3, 5).
  - Opening art still shows six flames although the approved prompt specifies five; keep this visible for final reviewer/owner review.
  - **Next:** render en, hi, te, mr sequentially, then run video QA per language and independent Visual/Audio QA. Stop at G2 for owner review.
- **Status 2026-11-27 16:25 IST — C0019 shared image generation running:**
  - English images are at scene 7/11; updated estimate is about 6 minutes for the image step and 12 minutes total, finishing around 16:37.
  - Early visual check: scenes 1–5 are on-style and readable. Opening scene has six visible flames although the approved prompt specifies five; hold for full contact-sheet review before deciding whether a regeneration is needed.
  - Do not start another heavy model while image generation holds the lock.
  - **Next:** finish images, inspect the set, create and QA the puppet rig, then render languages sequentially.
- **Status 2026-11-27 16:17 IST — C0019 shared image generation running:**
  - English images are at scene 3/11; updated estimate is about 16 minutes for the image step and 22 minutes total, finishing around 16:39.
  - Do not start another heavy model while image generation holds the lock.
  - **Next:** finish images, inspect the set, create and QA the puppet rig, then render languages sequentially.
- **Status 2026-11-27 16:14 IST — C0019 shared image generation running:**
  - English images started at 16:11. Scene 1/11 is complete; current estimate is about 62 minutes for the image step and 69 minutes total, finishing around 17:22.
  - The voice/G1 state below is unchanged. Do not start another heavy model while image generation holds the lock.
  - **Next:** finish images, inspect the set, create and QA the puppet rig, then render languages sequentially.
- **Status 2026-11-27 16:10 IST — C0019 voice complete:**
  - G1 is recorded as approved for en, hi, te, mr (2026-11-27 15:59:28 IST).
  - Voice and audio-only QA are complete for all four languages. QA reports #239, #241, #242, #244 are WARN; `speaker_consistency` passes in each. Remaining warnings are the approved hook-duration advisory and warn-only ASR for te/mr. Hindi scene 9 and Marathi scene 7 were regenerated after their first speaker checks failed.
  - Images and render have not started. `data/heavy.lock` is clear and 117 GiB is available.
  - **Next:** generate shared images in English; inspect them, create `rig.json`, pass `rig-qa`, then render sequentially. Telugu and Marathi remain `unreviewed-language`; native review is still needed.
- **Status 2026-11-27 15:48 IST — C0019 (Episode 17, Bhagiratha's Tapas):**
  - Research and episode strategy are recorded in `content/C0019/research/` and `content/C0019/strategy.md`; the brief and manifest now identify the actual sarga 42 story.
  - en/hi/te/mr scripts, hooks, and positive visual prompts are complete. All four pass lint with advisory hook-duration warnings only (estimates: en 52.83 s, hi 51.91 s, te 52.40 s, mr 53.35 s). The Telugu and Marathi scene 11 omission of Brahma's departure (1.42.25) was fixed.
  - Story QA: en 96, hi 95, te 78, mr 80. The te/mr scores are not native sign-offs; both remain `unreviewed-language`. Shortening the hooks below 2.2 s is optional; all remain under the 3.0 s hard limit.
  - Creative direction and new `dilipa` / `bhagiratha` character definitions are complete; images and `rig.json` are not. No voice, image, or render step has started. The progress display's `voice en 0/11` was not an active model job: there was no `data/heavy.lock`, and the running Python processes were dashboard, bot, and publish-queue services.
  - **G1:** owner approved all four scripts in Copilot chat. The manifest gate is not yet recorded because `STUDIO_OWNER_APPROVED` is unset in this session's shell. Do not start production until the owner records the approval from their own shell; then voice languages sequentially, followed by images, rig and render under the usual heavy-lock and QA rules.
- **Status 2026-11-16 21:40 IST:**
  - **Uploads:**
    - **YouTube:** Ep01–04 EN/HI and Ep05 TE/GU are live or scheduled. `publish-queue` holds 15 approved uploads under the 6/24 h cap: Ep01 GU/TE (now), Ep02–04 GU/TE, Ep05 HI/EN, and Ep06 in all 5 languages. The queue runs in the owner's terminal under caffeinate.
    - **Instagram:** Ep01 is live in 4 languages. Ep02 HI/EN failed at 20:00 and 20:30 with OAuthException 200, subcode 5258005, "API access blocked". The remaining launchd jobs (Ep02 TE/GU, Ep03–05) will fail the same way until the owner fixes access in Meta. After that, new times need a new Instagram G3.
  - **C0006 (Episode 06, The Divine Weapons, Bala Kanda 1.27–1.28; teaser 1.29.23):**
    - **Languages:** en, hi, gu, te and **mr** (new). This is the first episode in the 35–55 s format: en 53.5 s, hi 56.0 s, gu 55.3 s, te 54.1 s, mr 56.3 s.
    - **Gates:** G1 (re-approved 4×, after image prompt and hook fixes), G2 (with waivers) and YouTube G3 for 2026-11-20 (TE 18:30, MR 19:00, GU 19:30, HI 20:30, EN 21:30) are recorded. The YouTube uploads are queued. Instagram G3 is pending until access is fixed.
    - **Fixes made:**
      - The EN hook was changed to "…bowed before him" because Kokoro is deterministic and the old wording failed speaker_consistency (0.66).
      - HI scenes 5 and 9 were regenerated for speaker and pitch.
      - Images 03, 08, 02, 06 and 10 were redone. Scene 7 kept take 1 because take 2 was photorealistic. Image 02 was shifted down 96 px so the title zone is clear.
  - **Marathi:**
    - **Voice:** `maya2:Malini`, approved by the owner on 2026-11-16 (`content/C0006/voicepack/SUMMARY.md`; reference `profiles/voices/mr_Malini_ref.npy`). mr is `unreviewed-language`.
    - **Open issues:**
      - Whisper repeatedly hears म्हणाले/झ/ळ as Hindi-like forms. The owner waived this; a native listen is still needed.
      - The mr lint rate is uncalibrated (estimate 44.5 s vs 56.3 s rendered), so run `pipeline lint --calibrate` before the next mr script.
- **C0002 (Episode 02):** scheduled for 2026-11-16, HI 20:30 / EN 21:30 IST.
- **C0003 (Episode 03):**
  - **EN** is scheduled for Tue 2026-11-17 21:30 IST (`XziMigS1G0w`).
  - **HI:** the owner rejected the Veena version for pronunciation. It was re-voiced with **Maya 2 Malini**, and QA passes, including speaker consistency with the per-voice calibration.
  - **HI (Malini) approved by the owner and scheduled** for Tue 2026-11-17 20:30 IST (`fPFUIizlkl4`).
- **Voice decision (2026-11-16):** Hindi moves from Veena kavya to Maya 2 Malini, chosen via a listening pack (`python -m pipeline voicepack`). Malini is far more accurate and about 6× faster. Voice QA is now per voice: a stored reference centroid plus calibrated thresholds.
- **Other changes:** QA normalizes ज्ञ↔ग्य; the Veena lead-in was reverted; the audio folder records the voice used (`audio/voice.txt`) and QA uses it.
- **C0004 (Episode 04, Vishvamitra asks for Rama):** owner approved scripts, final videos and publish plan on 2026-11-16. Scheduled Wed 2026-11-18: HI 20:30 IST (`tuDnAZuQyGk`), EN 21:30 IST (`YgLlg2_Do7I`); publishAt verified by API read-back. Scene 4 image was regenerated twice (border, then Western bat-winged gargoyles) and edge-cropped. Hindi scene 12 was regenerated for a pitch spike.
- **Fixes 2026-11-16 (Ep04):** music padded to voice length (off-by-one crash); caption chunks keep splitting until each fits `caption_max_chars`; speaker QA now loads a reference for any voice id (`profiles/voices/<lang>_<name>_ref.npy`), with `en_af_heart_ref.npy` built from approved C0003-en. Without a reference, QA falls back to scene 1 as the reference, which causes false flags.
- **Instagram (2026-11-16): live.** @mr.aks.tale is connected through Meta Unified login: business portfolio, system-user token that never expires, IG id 17841412994195231, host graph.facebook.com (`instagram.py` handles both token types). Uploads go through a temporary cloudflared link. Reels set caption, cover, `audio_name`, `is_ai_generated=true` and `share_to_feed`. Scheduling uses launchd jobs (`pipeline/igschedule.py`): caffeinate keeps the Mac awake, tunnel failures retry, jobs remove themselves after success. **The Mac must be awake and plugged in at post time**, because Instagram has no server-side scheduling.
  - **Ep01 en/hi/gu/te published 2026-11-16 ~15:35 IST:** te DfzGhiriqnz, gu DfzG3qpD49H, hi DfzHMW2CNcl, en DfzHjJ4nBpc. Researched captions per `reports/Instagram Reels Ep01 audience strategy.md`.
  - **Ep02:** hi Tue 17 Nov 20:00 and en 20:30 IST scheduled (`python -m pipeline ig-jobs`). gu/te wait for owner G2.
  - **Token rotation:** the token was pasted in chat once; rotate it (revoke in Business settings, regenerate, `instagram.py setup` in the owner's own terminal).
- **Pending:** the owner must enable the YouTube Analytics API in GCP project 145069760719, then run `python -m pipeline analytics --force`; optional HF token (Indic-Speak/IndicConformer); old-episode Hindi re-voice was declined by the owner (2026-11-16); after each video goes live, the owner adds pinned comments and Related-video links manually.

- **Monitoring Phases 2–3 (2026-11-16, details in `docs/MOBILE_CONTROL_ARCHITECTURE.md` "Phases 2 and 3 implemented"):**
  - **What runs:** the private Telegram bot `@Chalkstudiobot` (`pipeline/bot.py`, `pipeline/notify.py`) and the read-only mobile dashboard (`pipeline/dashboard.py`, `127.0.0.1:8765` behind a cloudflared quick tunnel). They run as launchd `com.shortsstudio.bot`, `com.shortsstudio.dashboard` (web server) and `com.shortsstudio.tunnel` (cloudflared, separate so `python -m pipeline service restart dashboard` keeps the address); manage them with `python -m pipeline service install|restart|remove|status` (the queue is left alone unless you pass `queue --restart`).
  - **Secrets:** `secrets/telegram.json` and `secrets/dashboard.json` (mode 600).
  - **Dashboard address:** the current address is in `data/dashboard_url.json`, and a new sign-in link is sent to Telegram whenever it changes (`/link` re-sends it).
  - **Approvals** stay in chat; the bot and dashboard can only acknowledge issues.

- **C0011 · Bala Kanda Part 1, first YouTube long-form video (2026-11-18):**
  - Scripts en/hi/te: G1 approved by the owner in chat and recorded by the owner.
  - 41 wide 16:9 drawings, shared by all three languages.
  - 31 rigged scenes (13 character puppets, 18 objects), all passing rig QA.
  - Voices: hi needed 6 scenes and te 1 scene re-recorded for speaker consistency.
  - Rendered: en 9:21, hi 10:01, te 9:30, all at −14.0 LUFS, 1920×1080.
  - QA: Story and Final 100 in all three.
    - Visual warnings in all three: near_duplicates, because verse slides look alike, and safe_zones, calibrated on vertical Shorts.
    - Telugu also has the expected warn-only narration_asr and speech_rate.
  - **G2:** approved by the owner in chat, with waivers recorded (2026-11-18 23:20).
  - **G3 (YouTube):** approved for Thu 2026-11-19, te 11:00, hi 11:30, en 12:00 IST.
  - **Queue:** `/publish` added the three videos at the front of the publish-queue. The daily cap frees at about 10:21; the videos upload as private with `publishAt`.
  - **Packaging:**
    - Thumbnails 1280×720 (`pipeline/longform.py`): "Too young to fight?" per language, on scene 3.
    - Chapters come from timeline.json.
    - Titles are 42–49 chars; the en title lint scores 98.
    - Promo lines applied.
    - The "Full Kandas" playlists don't exist yet, so the uploader skips them; the owner hasn't asked for them.
  - **Owner, after going live:** pin the comment and add end screens in Studio.
  - **Fixes made during production:**
    - Images refused a silent placeholder fallback; mflux now runs from .venv.
    - `step_extras` skips a missing thumbnail spec.
    - Render now shares the primary-language images first.
    - Rig QA gained a `--scenes` filter, and rigs merge per-scene files from `content/<ID>/rig_parts/`.
- **Animation (2026-11-18):** chalk puppets (engine v3) are active for Ep10 onwards: `puppetstudio.py`, `pipeline rig-qa`, `content/<ID>/rig.json`. The AK01 puppet episode is approved and on hold until the Ayodhya Kanda chapter (§23.0).
- **Dashboard phone app (2026-11-18, owner chose option A):**
  - **Why:** the quick tunnel's address changes whenever the Mac sleeps or the network drops, so the home-screen web app kept breaking.
  - **Fix:** after each change, the tunnel writes the current address to a secret GitHub gist (`pipeline/linkgist.py`; token `secrets/github_gist.json`, gist scope only; state `data/dashboard_gist.json`). It retries every 5 min until the sync succeeds. The Telegram link message is sent only if the gist sync fails.
  - **App:** Flutter, `mobile/chalk_dashboard`. A WebView of the dashboard. It reads the gist on launch and on any failure, checks `/healthz`, and signs in through `/login?k=` once per address. It shows "Mac offline, retrying" with backoff (15/30/60/90 s), which stays under GitHub's limit of 60 unauthenticated requests per hour.
  - **Setup:** the bot's `/app` command sends a one-time setup code: base64 of `{gist id, login key}`.
  - **Build:** signed release APK at `data/mobile/ChalkDashboard.apk`. Keystore and passwords are in `secrets/android/`; keep them, because app updates must be signed with the same key. Rebuild with `flutter build apk --release` in `mobile/chalk_dashboard`.
  - **Live since 2026-11-18 12:02.** The token is gist-only; the first, over-scoped token was revoked. v1.0.1 is installed on the owner's phone over wireless adb, and it trusts only `https://*.trycloudflare.com` addresses from the gist, so a tampered gist cannot capture the login key.
  - **Owner advice:** turn off wireless debugging. To reinstall: `adb install -r data/mobile/ChalkDashboard.apk`, or copy the APK to the phone.
- **Brand (2026-11-17):** Chalk Tales package built locally (§27); new episodes run `pipeline promo <ID> --apply` before G3.

## 23. Exact next steps
**C0020 immediate:** G2 approved 2026-12-01; G3 approved 2026-12-01 for both platforms; next /publish (owner-run) for Dec 2 (YT en/hi 18:30, te 20:30, mr 12:30; IG hi 20:00, en 20:15, te 20:30, mr 20:45 IST).
**C0023 immediate:** production done 2026-12-02 (klein 03/05/09, rig 10 shots no waivers, renders en 54.6/hi 55.6/te 53.5/mr 55.9 s, all WARN, QA #289–#292); reviewer G2 in content/C0023/review_g2.md (no blocking fixes); G2 approved 2026-12-02 by the owner in chat ("approved": all warnings waived incl. hi/mr duration_target); waivers and gate:final recorded by the owner in the terminal 2026-12-02 (QA #289–#292); packaging done 2026-12-02 (publish.json en/hi/te/mr by packager, title lint 98 all four, en "Diti's Vow: Indra Splits the Unborn Son | Ramayana Ep 21" with thumb "SPLIT INTO SEVEN", promo applied, package-lint pass; te/mr need native review); proposed Sat Dec 5 YT mr 12:30, en/hi 18:30, te 20:30, IG te 20:00, mr 20:15, hi 20:45, en 21:00 IST (rotation ep 21); G3 approved by the owner in chat 2026-12-02 ("approve C0023 publish"); G3 recorded by the owner in the terminal 2026-12-02 for youtube and instagram (en,hi,te,mr); /publish 2026-12-02: gates OK all 8, YouTube en/hi/te/mr in publish-queue (behind C0021/C0022, daily cap 5; uploads private with publishAt), Instagram launchd jobs installed for Sat Dec 5 (te 20:00, mr 20:15, hi 20:45, en 21:00); next: verify publishAt read-back and record URLs after the queue uploads.
**C0022 immediate:** G1 recorded 2026-12-01; voice, images (klein edits 02/03/04/05/08), rig (9 shots, rig-qa pass, 1 waiver), render and QA done 2026-12-01 (en 52.93, hi 56.30, te 56.63, mr 54.0 s; all WARN, QA #283/#284/#288/#286); reviewer G2 in content/C0022/review_g2.md (no blocking fixes); G2 approved 2026-12-01 by the owner in chat ("approved all": all warnings waived incl. hi/te duration_target, scene 4 smoke kept); waivers and gate:final recorded by the owner in the terminal (QA #283/#284/#288/#286); packaging done 2026-12-01 (publish.json en/hi/te/mr, title lint en 98 with thumb "SHIVA DRINKS IT", promo applied, package-lint pass; te/mr need native review); proposed Dec 4 YT mr 12:30, en/hi 18:30, te 20:30, IG mr 20:00, hi 20:30, en 20:45, te 21:00 IST; G3 approved 2026-12-01 for both platforms (owner terminal); /publish 2026-12-01: gates OK all 8, YouTube en/hi/te/mr in publish-queue (waits for the daily cap; uploads private with publishAt), Instagram launchd jobs installed for Fri Dec 4 (mr 20:00, hi 20:30, en 20:45, te 21:00); next: verify publishAt read-back and record URLs after the queue uploads.
**C0021 immediate:** G1 recorded 2026-12-01; voice, images (klein edits 03 and 07), rig, render and QA done 2026-12-01 (en 50.8, hi 54.23, te 53.77, mr 51.37 s; all WARN, Final 100); reviewer G2 in content/C0021/review_g2.md; G2 approved 2026-12-01 by the owner in chat (all warnings waived, QA #279–282); packaging done 2026-12-01 (publish.json en/hi/te/mr, title lint 98, promo applied, package-lint pass; te/mr need native review); proposed Dec 3 YT mr 12:30, en/hi 18:30, te 20:30, IG hi 20:15, en 20:30, te 20:45, mr 21:00 IST; G3 approved 2026-12-01 for both platforms (owner terminal, channel chat); next /publish (owner-run) for Dec 3.
**C0019 immediate:** The latest opening image failed review (three people and three bowls instead of one person and five bowls). A clearer scene-1 prompt is prepared; lint and four-language visual parity pass. The previous G1 is stale. Obtain owner G1 for the current hashes before retrying only scene 1. Inspect it before cache sync; if it passes, refresh the shared raw/mask/depth assets, run rig QA, render and re-QA all languages. Preserve Marathi scene 9 until native listening. Only then prepare the G2 packet; the owner handles any waivers and final approval. G3 begins only after G2.
0. **Standing decisions (owner, 2026-11-18):**
   - **YouTube long-form strategy (owner, 2026-11-18, after the analytics review).** YouTube Shorts barely reached anyone (about 175 views for Ep01–03; only Ep01 Hindi entered the Shorts feed), while the same Reels drew about 14,000 views on Instagram (`data/reports/insights-2026-11-18.md`).
     - **Format:** **2 long videos per Kanda** on YouTube, each a **new continuous story** (one flowing narration, no per-episode hooks or end cards), **8–12 minutes**, **horizontal 16:9**, in **English, Hindi and Telugu**. Each uses the chalk-puppet engine with new wide drawings.
     - **Bala Kanda:** Part 1 runs from Valmiki to the divine weapons (Ep01–06 ground). Part 2 runs from the road to Mithila to Rama and Sita's wedding and Parashurama.
     - **Shorts:** unchanged on both platforms (all languages, daily, 35–55 s).
     - **Gates and duration:** the same three gates apply to each long video. The 35–55 s duration rule is for Shorts only; long videos target 8–12 min.
     - **Engine (built and tested 2026-11-18).**
       - `pipeline new … --format long` writes `format: "long"` in the manifest. `produce` and `rig-qa` then run the engine with `STUDIO_FORMAT=long`, and `frame.py` switches every size: 1920×1080 frame, 2112×1188 canvas, 1344×768 images, a wide-composition prompt suffix and captions at 0.88.
       - Lint and QA read the manifest format. Long videos target 480–720 s, warn above that, fail an estimate above 780 s, and reject renders at 900 s or longer at 1920×1080.
       - Verse and word cards are re-laid out for the wide frame.
       - Shorts (no format, or `short`) are byte-for-byte unchanged.
       - Still to do when the first long video reaches G3: the YouTube upload as a regular video (not a Short) with a 1280×720 thumbnail and chapters in the description.
   - **Animation from Episode 10 onwards** is the chalk-puppet engine v3 (§30). `pipeline new` defaults to `engine_version: 3`.
   - **Per-episode flow:** after images, write `content/<ID>/rig.json`, then run `python -m pipeline rig-qa <ID> --lang <primary>` until every scene passes, then render. The creative-director composes drawings for puppetry.
   - **Unchanged:** Ep01–09 stay on engine v2.
   - **AK01 (Ayodhya Kanda sample, approved) is on hold.** Schedule or publish it only when the series reaches the Ayodhya Kanda chapter, and raise it with the owner at that point.
1. Episode 05 (C0005): Tataka (Bala Kanda 24–26; teaser verse 1.24.26). Only start when the owner asks. Flow: `new` → research/strategy/audience → EN+HI scripts (original Hindi) + hooks → G1 → produce EN (af_heart) then HI (`maya2:Malini`; regenerate flagged scenes with the speaker/pitch check) → `qa` → manual image review (watch for borders, Western fantasy demons, Ravana depiction) → metadata + schedule (evening, HI 20:30 / EN 21:30, one episode per day) → G2/G3 → `publish --yes`.
2. Analytics snapshots once the API is enabled; then run the optimization pass.
3. After the owner provides `HF_TOKEN`, run the adoption plan in `reports/Shorts studio voices and tools.md` §plan.

## 24. Testing
- `python -m pytest -q tests` (unit tests: captions, DB, scheduler, QA scoring, fonts, profiles).
- Smoke test: `python -m pipeline status`, `python -m pipeline trending`, `python -m pipeline qa <ID> --lang <l>` on any rendered variant.
- A render regression check uses an existing work dir: `python studio.py "<topic>" --style pixel` re-renders from cache in seconds.

## 25. Recovery & resume
- `python -m pipeline status <ID>` shows the next action; manifests record each stage with timestamps, and the `runs` table records failures.
- Interrupted production: rerun the same `produce` step. Cached scene assets are reused, and only missing ones are regenerated.
- One bad scene: delete `img/NN_raw.png` or `audio/NN.wav` + `audio/NN.words.json` and rerun. Optionally set `"seed"` / `"voice_seed"` on that scene.
- An OAuth token expired (Testing mode, about 7 days): the next command opens the browser sign-in again.
- Legacy Episode 01 assets live in `out/ramayana-ep-01-…/` (`final/` holds the published files); C0001's manifest points there.

## 26. Studio upgrade research (2026-11-16) — awaiting owner approval
The owner asked for a full audit and research plan before any change. Nothing was implemented, and no approvals or episodes were touched. Documents:
- `docs/WORKFLOW_AUDIT.md` (stage-by-stage audit, priorities; agents 10→5+1; QA scoring; learning-loop rules)
- `docs/VIDEO_QUALITY_UPGRADE_PLAN.md` (35–55 s beat framework and word budgets, readable frame 0 and reveal modes, shot grammar, visual bible with per-world accents, character consistency method, sound direction and mix chain, 27 prioritised changes)
- `docs/TOOLS_AND_SKILLS_RESEARCH.md` (ranked tools with licences; nothing external worth installing in Claude Code; do-not-use list)
- `docs/MOBILE_CONTROL_ARCHITECTURE.md` (private Telegram bot daemon + Claude Code Remote Control; optional dashboard pending a licence decision)
- `docs/GROWTH_AND_MONETIZATION_STRATEGY.md` (one channel + one IG account for now; YPP changes on 1 Feb 2027; inauthentic-content risk; compliance fixes)
- `docs/PRODUCTION_ROADMAP.md` (phases A–E)
- Notes: `research_notes/Studio upgrade research/`

**Key verified findings**
- All 20 rendered videos run 74.8–111.2 s, while the target is 35–55 s and the hard limit is under 60 s. The cause is that the 60–90 s target is written into the storytelling skill, the scriptwriter agent and §9, and QA only rejects over 180 s.
- Frame 0 is a blank board.
- Publish approval is not tied to platform, time or file hash. Instagram approval overwrote the YouTube record for C0001/C0002, and publishing never checks the QA verdict.
- Z-Image Turbo ignores negative prompts, and character consistency is text only.
- Analytics have no data yet; the API is not enabled.

**Owner approved all research documents (2026-11-16).** The owner added a disk cleanup step, now **implemented** as `python -m pipeline cleanup`; see the policy in `docs/PRODUCTION_ROADMAP.md` §7b.
- **Default is a preview.** `--models` / `--tools` widen the scope, `--apply` deletes, and every deletion is logged in `data/cleanup_log.jsonl` with its restore command.
- **Produce guard:** `produce` warns below 20 GB free and auto-removes only the safe tier below 10 GB.
- **Measured 2026-11-16:** 86.9 GB free; 45.0 GB reclaimable, mostly the 32.8 GB of full Z-Image weights, which are unused because the local 4-bit model renders with the HF cache hidden.

**Decisions pending (owner)**
- Decided 2026-11-16 ("do all the improvements except mobile"): 35–55 s target (O1), YouTube `synthetic: true` (O2), OFL fonts (O3), approval-record redesign (O4), frame 0 ≥70% drawn (O5), CLAUDE.md voice line → Maya2 Malini (O8), gu/te `unreviewed-language` cohort (O9), agents 10 → 5 + 1 dormant (O10).
- Out of scope for now: Telegram bot and Remote Control (O6), dashboard licence route (O7).

### Implementation status (2026-11-16 evening)
- **Wave 1 and Wave 2 done:** commits 0496b0e, dd9cc60, de71b37. Phase C (mobile) is deferred by the owner.
- **Owner decisions (in chat):**
  - Keep the macOS fonts; OFL only with `"fonts": "ofl"`.
  - Parallax approved: `depth: auto` by default on engine v2 (figure mask where usable, otherwise depth layers), plus breathing.
  - New opening / engine v2 approved; new episodes get `engine_version: 2`.
  - Approvals happen in chat only, in three steps (script → videos opened in Finder → schedule for YT+IG). The owner removed the terminal approval hook. Claude records approvals with `STUDIO_OWNER_APPROVED=<ID> … --channel chat --note '<owner quote>' --yes` (allowed in `.claude/settings.local.json`), and only after the owner approves in chat.
- **Instagram catch-up schedule:** one episode per day at TE 19:00, GU 19:30, HI 20:00, EN 20:30. Ep02 is all today (te/gu moved to 21:00 / 21:30); Ep03 17 Nov, Ep04 18 Nov, Ep05 19 Nov.
- **Wave 3 next (Phase E tests, one heavy model at a time):** FLUX.2 klein reference conditioning (A9), Z-Image ControlNet (E5), ACE-Step / Magenta music beds (E4), Indian painting style stills (E2), chalk LoRA pilot (E1), LTX-2.3 hero shot (E3), commercial aligner (E9), Manim (E10). E6–E8 wait for their data triggers.
- **Owner optional:** `instagram_manage_insights` permission + a new token, for Reel stats.

## 27. Brand: Chalk Tales and cross-promotion (2026-11-17)
- **Owner decision:** one brand name, **Chalk Tales**, on Instagram (@aks.chalk.tales, live) and YouTube (renamed by the owner on 2026-11-18 from Knowledge PowerBank to **Chalk Tales**, handle **@aks.chalktales**; @aks.chalk.tales was taken; `brand.youtube.active_url` switched). Everything was built locally; no live account, published or scheduled item was changed.
- **Config:** `profiles/brand.json` (name, positioning, colours slate #14191C / chalk #F2EFE6 / gold #E8BE6E, fonts, IG handle/url, YouTube current/planned with one `active_url` that stays on the current channel until the rename is confirmed, collab email, per-language CTA lines en/hi/gu/te/mr with gu/te/mr "needs native review"; `projects.<slug>.overrides` for other series).
- **Promo:** `python -m pipeline promo <ID> [--lang] [--platform] [--dry-run|--apply] [--force-reapproval-needed]` (`pipeline/promo.py`) inserts the Instagram follow + collab lines into the YouTube description, the IG handle into `pinned_comment`, and one "watch on YouTube, link in profile" line above the Instagram hashtags; idempotent; enforces IG 2,200 chars / ≤5 hashtags and YT 5,000 chars; refuses G3-approved sections (G3 hashes each platform section) and anything already uploaded. Runs **before G3** (content-pipeline step 11b, packager notes). `publish.py` warns (never blocks) when the line is missing. `promo --audit` → `data/reports/promo-audit-<date>.md`.
- **Audit 2026-11-17:** all 60 platform sections of C0001–C0007 lack promo and all are G3-approved, scheduled, queued or live, so nothing was applied; proposed text is in the audit for manual Studio/app edits if the owner wants them. C0008 has no publish.json yet and will get promo before its G3.
- **Assets:** `python -m pipeline.brandart` → `data/brand/` (YouTube banner + crop-guide preview, bow-and-arrow profile picture, `mark_preview.png` old vs new at 1080/110/40 px, 4 highlight covers, `brand_review.png`). The mark was redesigned the same day: a 45° recurve bow at full draw with the arrow pointing upper-right, because the old arc-plus-vertical-arrow read as an umbrella. The old `instagram_profile_bow.png` is kept unchanged.
- **Docs:** `docs/BRAND.md` (positioning, voice, names, colours, logo use, IG name/bio, YouTube description and playlists, cross-promotion rules, owner checklist for the live accounts); `docs/MEDIA_KIT.md` template filled by `python -m pipeline mediakit` from real analytics only ("not yet available" otherwise).
- **Owner to do:** apply the checklist in `docs/BRAND.md`; confirm the YouTube rename so `brand.youtube.active_url` can be switched; unlist or privatise the unrelated July 2025 videos (`brand.youtube.external_channel_items`, shown in every audit); the channel description now says "chalkboard-style animation", not "hand-drawn"; native review of gu/te/mr CTA lines.

## 28. Ayodhya Kanda animated sample AK01 (2026-11-17) — awaiting owner review, nothing integrated
- **What:** first real-animation sample of AK01 "Rama's Crown Was Ready" in the owner-approved anime-film look (benchmark `data/anim_lab/keyframes/king.png`), Hindi (maya2:Malini) + English (Kokoro af_heart). Lab only: `data/anim_lab/` (gitignored); no pipeline code, approved content or schedule touched; nothing published.
- **Consistency system (locked):** FLUX.2 klein 4B q8 (Apache-2.0) reference edits from per-character front anchors + location plates; registry with sha256/prompts/seeds in `profiles/characters/ayodhya_kanda.json` → `locked_refs` (Dasharatha, Rama, Sita, Manthara, 5 locations, 11 AK01 keyframes). Reuse these files for every later Ayodhya episode; never regenerate.
- **Done (20:40):** finals `data/anim_lab/AK01/AK01-hi.mp4` (52.8 s) and `AK01-en.mp4` (48.0 s), all 11 shots real LTX-2.3 animation, −13.9 LUFS, speaker_consistency pass; 540p proxies + contact sheets beside them. Awaiting owner review (the style change itself is still an owner decision). Open: cinematic character sheets beyond the fronts. Details: `data/anim_lab/AK01/STATE.md`, `docs/ANIMATION_RESEARCH.md` §7.

## 29. Continuity editing layer (2026-11-17) — prototype, awaiting owner A/B review
- **Why:** the owner said AK01 "feels like multiple independent video clips simply stitched together". Measured causes (`research_notes/Continuity editing/ak01_boundary_analysis.md`, numbers in `data/anim_lab/AK01/analysis/boundaries.json`): every cut sat 0.12 s before a narration line, with picture, caption, title, ambience and motif all changing on one frame; clips played whole from frame 0, retimed 0.77–1.19× with frame blending and frozen under dissolves; 12 vs 24 fps cadence flips; camera moves that stop or reverse at cuts; time of day jumping (night → day → night at shots 7–9).
- **Research:** `research_notes/Continuity editing/editing_craft.md` (craft rules, decision table, limits: ≤3 soft transitions and ≤1 dip per Short, no whip pans in Ayodhya), `tools.md` (free, commercial-OK tools with timings on this Mac). Verdicts: keep numpy + PIL + ffmpeg as the compositor; OpenCV DIS optical flow for motion, interpolation and cadence repair; DaVinci Resolve rejected for automation (Python scripting is Studio-only from 21.1); RIFE (MIT) only for in-shot speed ramps, later; FILM (archived) and DINOv3 (custom licence) avoided; MLT/Shotcut optional later for an editable timeline.
- **Engine:** `pipeline/continuity.py` (generic, not yet wired into `produce`). Steps: `measure` (per-frame pan/zoom/local motion, luminance and Lab colour, cadence; cached per clip) → `window` (usable in/out: drops flicker, pops and light changes with no camera move, such as self-fades and pulses, with a 4-frame guard) → `decide` (one transition per boundary from the story beat in the edit spec: turn → held indigo dip, time_jump → 1 s dissolve on live frames, simile → cut with 0.7 s sound lead, parallel → J-cut sound bridge, reveal → L-cut, same_scene/new_place → cut; plus automatic flags for jump cuts, screen-side flips, camera reversals, cadence mismatch; then enforces the limits) → `allocate` (dynamic programme that moves each cut −0.75…+0.75 s off the line start so every shot fits its clean footage) → `retime` (rate 1.0 window chosen so both ends are in motion and outgoing pushes are not cut at peak acceleration; otherwise motion-aware stretch that slows only still frames (down to 0.4×) and moving frames at most to 0.9×, with optical-flow interpolation, never frame-blend ghosting) → `camera` (light digital push on static shots, ≤4%, and zoom carry across cuts, total ≤6% crop) → `grade` (per-shot Lab match toward its time-of-day group: night/dusk caps, vignette) → `repair_cadence` (on-twos clips rebuilt to 24 fps by interpolating the duplicate frames) → `report` (Markdown table of every decision with its reason and flags). Output 24 fps so rate-1.0 shots map frame for frame.
- **AK01 Version B:** `data/anim_lab/AK01/scripts/assemble.py --cut b en hi` (edit spec `EDIT_SHOTS` / `EDIT_BEATS`; Version A path unchanged) → `data/anim_lab/AK01/AK01-{en,hi}-B.mp4` (+ 540p, `-B.timeline.json`); per-language plans `analysis/edit_plan_{en,hi}.{md,json}`; cut sheets `analysis/contacts/{B}-{en,hi}-cuts.png`. Audio rebuilt with J/L beds keyed to picture cuts (hall birds under shot 1, roar and thunder 0.7 s before the peacocks, heartbeat entering under the embrace, fire under the dissolve, nagada 1 s under the shrine and 1 s into Manthara, wind and music carried into the end card); titles 0.6 s after their cut, verse 0.9 s after; "Next" shown only on the end card; chalk-line bloom at the open and a chalk drain into the end card. Results: en 48.0 s, hi 52.75 s, −13.9 LUFS, TP −1.6/−2.0 dB, 1080×1920 at 24 fps; render 106 s (en) and 117 s (hi) on the M5 under `heavy.lock`. `clips/` and the Version A finals are byte-identical before and after (md5 checked).
- **Editing cannot fix (regeneration flagged, owner's call):** s08 is daylight in a night scene (grade softens it only); s03 is a jump cut from s02 (same king, parasol and axis; needs a low angle or a cutaway); s06 fades itself to dark from frame 60 (only 2.5 s clean, so the Turn dip sits partly over the end of line 6); s05 has light pulses (frames 31–73 clean); s10/s11 read as afternoon against "lamps for the night"; Rama changes screen side at 5→6 and 8→9.
- **Superseded direction (2026-11-17, later):** the owner discarded the anime/painterly/cinematic look for Ayodhya Kanda (see §30). The continuity rules above still apply to the new chalk-puppet direction.
- **Workflow for future episodes (all Kandas, languages, genres):** (1) at G1 the creative-director adds per-shot `time`, `place`, `subject`, `size`, `intent`, `screen` and per-boundary `beat` to the shot list; (2) before rendering, run the planner on an animatic (keyframes plus voice) to lock cut points, and render 121–145 frames so every shot has handles; write motion direction and end pose into the prompts; (3) after rendering, `measure` + `window` the clips, and regenerate any shot the report flags before assembly; (4) assemble with `continuity.plan`, then review the cut sheet; store the plan with the timeline for G2. Integration into `produce` waits for the owner's A/B verdict and the Ayodhya style approval.

## 30. Chalk-puppet animation (Kathputli style) (2026-11-17) — prototype, awaiting owner review
- **Direction (owner, 2026-11-17):** drop Pahari Gold, anime, painterly and cinematic 2.5D. Return to the original chalkboard illustrations and bring them alive with subtle, deliberate string-puppet movement: only what the line needs moves, everything else stays still, and the chalk grain, strokes, board and character designs stay exactly the drawing's own. The §28 LTX/FLUX anime sample and its locked refs are no longer the Ayodhya look.
- **Research:** `research_notes/Chalk puppet animation/tools.md`. Verdict: deterministic 2D cut-out puppetry in our own numpy/OpenCV compositor beats AI video for this style (AI video smooths chalk grain and flickers texture). Usable: OpenCV, numpy, scipy (already installed); libigl (MPL-2.0) and SAM 2.1 (Apache-2.0) as optional later helpers; MI-GAN (MIT) or LaMa (Apache-2.0) as optional better fills. Avoid: Triangle/meshpy (non-free commercial), LivePortrait's InsightFace (non-commercial), bizarre-pose (AGPL), DrawingSpinUp (no licence, CUDA). Excluded as paid: Spine, Moho, Live2D PRO, Rive export. Blender headless only as a fallback for a real perspective turn. MediaPipe found a pose on only 1 of 3 chalk figures, so joint placement needs a person to confirm.
- **Engine:** `puppet.py` (root, beside `chalk.py`; not wired into `produce`). `Puppet`: bones with parents (forward kinematics), each bone owns a traced part; each part is a rigid chalk cut-out moved with one affine (cubic resampling keeps grain), drawn in z-order, with a shared joint disc at each pivot so elbows and necks stay covered; part opacity follows the chalk ink so dark board around a part never blocks what is behind it. Actions are `{bone, deg, at, dur}` (or root `dx` with `hop`/`steps` for puppet steps), eased with a string-style overshoot and settle; idle sway and breath around the string point. `Elements`: displacement fields for flags (wave from the pole), hanging cloth (pivot top), trees (pivot bottom), rigid swings (whisks, lamps), flames (flicker + optional ignite time), drifting clouds; chalk-stroke birds. `Stage`: background plate with only the moved pixels filled (`fill_holes`, Telea + chalk grain), elements, puppets, then a 3-frame chalk "boil". Falling petals reuse `chalk.Overlays`. Board, chalk conversion (`chalk.chalk_from_image`, palette `ayodhya`), camera and captions reuse `chalk`/`studio`. No new dependencies.
- **Prototype:** `data/anim_lab/AK01_puppet/` (lab, gitignored): illustrations `illus/` (Z-Image Turbo, series chalk prefix, bible prompt for Dasharatha; 3 seeds each, picks 7202/7202/7303), rigs `rigs/proto.json` (parts, joints, actions keyed to narration lines and fractions, elements), scripts `scripts/{gen,proto}.py`. Output `AK01-puppet-proto-{en,hi}.mp4` (20.8 s / 22.4 s, 1080×1920 at 30 fps, −13.7/−13.8 LUFS): (1) Dasharatha on the throne lowers his raised hand and droops his head on "longed to rest", then lifts both on "proposed Rama"; chamara whisk, banners and hanging lamps move; (2) terrace: Rama steps in, the king leans and reaches to his shoulder on "embraced", both look up on "Pushya"; flags, tree, cloth ends and birds move; (3) city at dusk: flags flutter, clouds drift, petals fall from "flowers", lamps light far to near on "lamps for the night". Render about 2.5 s per output second on the M5, no heavy model at render time.
- **v2 after owner review (2026-11-17):** owner: "pillars moving", Rama's "waist doesn't fit his lower body", "movements aren't logically correct". Fixes, now rules for every puppet shot:
  - **Cut-outs only.** Environmental objects (banners, whisks, lamps, flags, trees, flames) are rigid cut-outs too, never a bent region. Character pixels are subtracted from every object cut-out.
  - **Figure masks.** Character parts are intersected with the BiRefNet figure mask (dilated 9 px), so railings, pillars and buildings behind a figure never move.
  - **Whole figures.** Every figure is one connected puppet (legs → torso → head and arms) with shared joint discs. Standing figures keep their feet planted; sway and breath act only above the waist. Seated figures breathe only in the torso.
  - **Logical movement.** Gestures continue the drawn pose: the weary hand sinks, the proclaiming hand rises higher, the father's hand comes to rest on the son's chest, the son bows from the waist. Shoulders rotate at most about 30°.
  - **Locked stage.** No handheld jitter in puppet shots; only a slow push.
  - **Motion-map QA.** Before showing a shot, render it with a motion map (every pixel that changed is marked red) and confirm only the intended things move.
  - **Removed.** Cloud drift (rectangular strips) and garland sway were dropped. Outputs: `AK01-puppet-proto-v2-{en,hi}.mp4`.
- **v3 after second owner review (2026-11-17):** owner: Dasharatha's "shoulder gets completely cut off"; wants "a lot of movements" that are "possible as in real life", with no "arm breaking". Changes:
  - **Mesh skinning.** Rigid cut-outs were replaced by a deformable mesh per figure (scipy Delaunay, 8 px spacing). Skinning weights come from the traced part labels, blended smoothly across each joint (shoulder about 0.035 × width, elbow about 0.022). Rendering is forward triangle rasterisation with one cubic remap, so shoulders, elbows, necks and waists bend like skin and cloth instead of separating. There is no fold-over ghosting and no new dependency.
  - **Follow-through.** `follow` bones lag a parent (scarf, hanging arm, cloth).
  - **Revealed gaps** are filled dimmed, so they read as shadow.
  - **Draw the story pose; animate around it.** A single flat drawing cannot show a large reach: the hidden inner arm folds. So each illustration is generated in the narration's key pose (for example the father's arm already around Rama), and the motion stays anatomically small and rich: breathing, head turns and nods, a lean, a pat, a bow, looking up, cloth swing, plus environmental motion.
  - **Joint caps.** About 25° at elbows, 20° at shoulders, and no lifting of a hand that rests on something (the hidden surface beneath would show).
  - **Outputs:** `AK01-puppet-proto-v3-{en,hi}.mp4`. The terrace now uses the embrace drawing `illus/p2b_embrace_7603.png`, and the king's resting hand is rigged to Rama's shoulder, so it moves with Rama.
- **v4 after third owner review (2026-11-17):** owner: the whisk feathers moved but its handle stayed still, plus "multiple issues"; "figure out an automated checklist, and verify the issues and fix them before delivering". Changes:
  - **Automated motion QA, `pipeline/puppetqa.py`.** Run with `proto.py --qa`. Rendering refuses unless every shot passes; `--force` overrides. Each shot writes a report plus a crop sheet (rest vs peak, or original vs frozen rest) to `work/qa/<shot>.{json,png}`. Checks:
    - `rest_fidelity`: with all motion frozen, the frame must reproduce the drawing.
    - `torn_stroke`: a still stroke cut from a moving one. Inside characters the figure mask decides; for objects the test is the same colour on both sides of the cut and the stroke crossing it.
    - `split_surface`: one surface torn between two characters.
    - `orphan_fragment`: a small piece of a moving object left behind.
    - `lost_ink`: a moving object loses or gains drawing.
    - `fold`: crushed or flipped mesh triangles inside visible area.
    - `exposed_patch`: an uncovered fill that changes the image, in scenes without a plate.
    - `background_seam`: an uncovered area does not continue its surroundings.
    - `joint_limit`: a per-bone `limit` in the rig, defaults by joint type.
    - `pop`: a jump of more than 9 px between frames.
    - `contact_drift`: resting hands and planted feet must stay put.
    - `double_owner`: one drawn pixel owned by two moving objects.
  - **Waivers.** A flag I verified on the sheet as invisible or as correct occlusion becomes a `qa_waive` entry in the rig with the check, box and written reason; it is reported, not hidden.
  - **Engine rules learned from the flags.**
    - Every moving object is completed underneath whatever is in front of it. A body part is extended in a narrow band (about as wide as the motion) under overlapping parts of its own and of other characters. A cloth or object behind another object is completed from a clean background plate, colour-matched to that object.
    - Semi-transparent overlaps, such as feather strands over a banner, are alpha-matted against the actual composite behind them, so the rest frame is exact.
    - Clean background plates come from FLUX.2 klein reference editing (`plates/`): the same drawing without the moving figures and objects. A plate is used only for large reveals whose surroundings match; otherwise the local background is continued. Wherever nothing covers a pixel at rest, the background is always the original.
    - Ownership is exclusive. The front character claims only pixels it actually draws; character coverage stays inside its own traced outline, and traced outlines are authoritative over the figure mask.
    - Objects are colour cut-outs: flags, banners and flames keep only their saturated pieces, with their chalk edge, and never take spires, pillars or clouds.
    - The whisk rotates together with the attendant's forearm about the elbow, so the hand holding it moves.
    - Each body part is its own mesh. Parts blend only at a real joint, and only within the limb's width (`blend` and `width` per bone). Parts that merely touch, such as a hand on a dhoti or a scarf beside the body, move independently.
    - Resting limbs are `pin`ned, so the hand stays and the shoulder flexes.
    - Large rotations of arms drawn against the body are forbidden: shoulder about 6°, with gestures led by the elbow.
    - Scenes crossfade directly into each other; no blank board.
  - **Outputs:** `AK01-puppet-proto-v4-{en,hi}.mp4` (20.0 s / 21.7 s, −13.7 LUFS). All three shots pass QA, each with its recorded waivers.
- **v5 after fourth owner review (2026-11-18):** owner: Dasharatha's "upper arm still breaks" on the throne, and "the background waving flag also moves along with Dasharatha's body" in the embrace. Both had passed v4 QA, so each became a new check before it was fixed:
  - **`body_gap`.** An area of a character's body is uncovered with nothing behind it (counted where two traced parts overlap, or under another character).
    - Cause: the raised forearm uncovered about 40 px of sleeve; completion was a fixed 10 px band, and meshes only covered visible pixels.
    - Fix: each part's mesh covers its visible plus completed area, and the completion band adapts to the actual motion of the parts in front (`max_motion`, up to 70 px). Completion uses a drawn underlay when one exists (`underlay`: FLUX.2 klein edit of the character with the front part removed, for example `plates/p1_king_underlay.png`); otherwise it is inpainted from the part's own chalk and re-grained. Completion happens only under opaque front pixels.
    - Movement rule learned: a forearm drawn in front of the shoulder may not swing outward, because the hidden shoulder edge has no reliable drawing. The weary hand drifts inward and returns exactly to its drawn pose; the proclamation is carried by head lift, chest and nod.
  - **`line_captured`.** A straight scenery line (pole, rail) belongs to a moving character.
    - Cause: the small flag's white pole ran behind the king's hair inside his traced outline.
    - Fix: `scenery_lines` (Hough) are removed from character cut-outs whenever most of the line lies outside the figure mask. Near-vertical lines are extended through the character so pole pixels between hair strands stay still, and removed scenery always keeps the original pixels.
  - **`object_captured`.** A character's cut-out contains a coloured object's pixels (flags, banners, flames are claimed first).
  - **Physics rules added.** Cloth hanging from a shoulder (Rama's scarf) is `pin`ned: it blends with the shoulder at the top, and its hem stays put under gravity instead of swinging with the waist. Element holes cover only the ink they draw, so no blots appear around the tree.
  - **Gate.** All three shots pass; verified waivers are recorded per shot.
  - **Outputs:** `AK01-puppet-proto-v5-{en,hi}.mp4`.
- **Owner approval and pivot system (2026-11-18):** the owner approved v5 ("approved") and asked for pivots on characters and objects, so parts can only move logically. Changes:
  - **Templates, `profiles/rigs.json`.**
    - `human_standing` and `human_seated` skeletons with named pivots: seat or ankle_mid, waist, neck, head_top, shoulder/elbow/wrist/hand on both sides, and hip/knee/ankle/toe on both sides.
    - Each bone has an anatomical limit (degrees from the drawn pose), a blend width and contact rules: seated legs and standing hips stay put.
    - Object pivot templates: flag (pole), banner (top edge), hanging lamp (chain point), tree (trunk base), flame (wick), wheel (axle, `spin`), door (hinge), handheld prop (follows a hand bone, `attach`, with optional swing about the grip), hanging cloth (pinned at the hem).
    - Rules: only hips and torso may shift, at most 6 px; a joint may separate at most 2.5 px.
  - **Rigs declare pivots only.** A rig gives `template` plus `joints` (pivot positions); `puppet.resolve` builds bones, hierarchy and limits. Custom bones are still allowed (joined palms, a hand resting on another character, a scarf).
  - **New QA checks.**
    - `joint_gap`: a part pulls off its pivot.
    - `unpivoted_motion`: a part slides instead of turning, or shifts too far.
    - `object_without_pivot`: a moving object has no declared pivot.
    - Per-template joint limits.
    - Every shot also gets a pivot sheet, `work/qa/<shot>_rig.png`, with joints, bones, pinned joints (red) and object pivots (cyan).
  - **First run.** The checks caught v5's head sliding on the neck and the chest sliding off the waist; heads and chests now only turn about their pivots. All three prototype rigs migrated to the templates.
  - **Outputs:** `AK01-puppet-proto-v6-{en,hi}.mp4`. All shots pass.
- **Limits:** 2D only (a head can tilt, nod and shift but not truly turn from profile to front); large limb moves reveal a filled background, so actions stay small; rig fitting is manual today (about 10–15 min per illustration: trace parts, place joints); illustrations must be composed for puppetry (limbs clear of the body, side or three-quarter views). Rama's blue skin from the image model becomes a dusky dark tone through the series palette.
- **Plan for all 11 shots:** `research_notes/Chalk puppet animation/ak01_shot_plan.md`.
- **Full episode (2026-11-18, owner approved the v6 prototype and the pivot system):**
  - **Rig.** `rigs/ak01.json`, 10 illustrations for 11 lines; the throne covers lines 2–3.
  - **New drawings.** 7 new illustrations in `illus/`: s01_window, s04_peacocks, s05_rama, s07_dream, s08_urge, s09_fast, s11_manthara (seed 10303).
  - **QA.** Every shot passes `proto.py --rig=ak01 --qa`. Waivers are recorded per shot, each verified on its QA sheet.
  - **Engine and QA changes:**
    - `exposed_patch` skips reveals that are plain dark board, matching the board around them (`plain_board`).
    - Holes keep the original pixel where the drawing is board-dark and the rest cover is weak. This removes grey rings in dark gaps inside figures.
    - Swing gains `side` (one-directional swing).
    - `proto.py --only` now uses the same per-shot seed as the full render. Before this, a shot could pass alone and fail in the full run.
  - **Motion learned the hard way** (each item failed QA first):
    - A resting arm (elbow on an armrest, hand on a sill or parapet) is pinned, and then the torso may not lean, because the pinned limb tears from the moving chest. Weight and intent are carried by the head instead.
    - A head whose hair overlaps a pillar or rail cannot turn: the cut-out carries the pillar strip with it (Sita, s09).
    - A long tail lying over a railing stays still (peacock, s04).
    - A flame's halo is never cut: flames flicker in brightness and sway at most 1.5 px.
    - Hair and crown tips must sit inside the head part, and elbow tips inside the arm part.
  - **Cut on purpose** (each looked wrong at frame scale and is noted for the owner):
    - the chamara whisk swing on the throne: its arm turned about the hand, and moving the stick uncovered a grey patch on the pillar capital;
    - the s07 curtain stir;
    - the small peacock's head bobs (its neck shredded);
    - Rama's and Sita's head moves at the fire (pillar overlap);
    - torso leans in s01, s07 and s11.
  - **Outputs:** `AK01-puppet-{en,hi}.mp4` (en 52.2 s, hi 56.9 s, −13.9 LUFS). **Owner approved 2026-11-18** after the chalk draw-in, the shloka slide and the chalk sound at 0.12. Nothing is published or scheduled; publishing still needs metadata, a schedule and G3 through the manual `/publish` skill.
- **Owner review of the full episode (2026-11-18):** "video is good". The owner asked for two changes, both now in `proto.py`.
  - **Chalk drawing first, then the drawing comes alive.** Each shot is drawn in stroke by stroke with the series engine's `chalk.reveal_order`, chalk stick and dust: 2.0 s for the first shot (`draw_first`), 1.0 s for the others (`draw`). The chalk-scratch sound plays during each draw at `CHALK_SFX_SCALE = 0.12` × the approved `CHALK_SFX_GAIN`. The owner asked three times for it quieter: 0.6, then 0.3, then 0.12.
  - **Dedicated shloka slide, as in the series.** The rig shot `verse_card` (`card: "verse"`, `hold`) is drawn with `chalk.text_scene` in reading order. A preceding shot can end early with `cut_frac`: s08 cuts at 55 % of line 7, and the card carries the rest of the line plus `hold` (1.2 s) of verse-only time.
  - `chalk.text_scene` now vertically centres verses with fewer than four lines. Four-line verses render exactly as before.
  - **Open text question for the owner.** The card shows the script's half verse, श्व एव पुष्यो भविता / श्वोऽभिषेच्यस्तु मे सुतः (2.4.2). A search snippet from sanskritdocuments.org gives "श्वोऽभिषेच्येत मे सुतः" and the second half "रामो राजीवताम्राक्षो यौवराज्य इति प्रभुः". The page itself returned 403, so the full verse is unverified and not used.
- **Production integration (2026-11-18, owner: "from ep10 onwards I want videos to be generated like this"):**
  - **Engine v3.** `puppetstudio.py` renders inside `studio.step_render` whenever `engine_version >= 3`. It uses the series timings (`studio.scene_timings`), captions, titles, overlays and `chalk.plan` (draw windows and transitions).
  - **Each scene:** drawn with the chalk stick, then animated from its `rig.json` shot. Verse and shloka scenes are chalk cards with their verse-only time.
  - **Transitions:** `erase`, `black`, `crossfade` and `dip` work; others render as a cut.
  - **Chalk sound:** scaled by `chalk.PUPPET_CHALK_SFX_SCALE = 0.12` in `chalk.sound`.
  - **Gate:** `pipeline rig-qa <ID> --lang L` (also `python puppetstudio.py <content>/<lang>`) writes `<lang>/rigqa/` sheets plus a summary. Render runs the gate first and stops on failure; `STUDIO_RIG_FORCE=1` overrides, and only the owner may ask for that.
  - **Rig file:** rig coordinates refer to the cropped scene still, the same one the chalk layer uses. One shot per scene (`"scene": i`); actions use `"line": i` (scene index) with `frac`/`offset`.
- **Disk cleanup (2026-11-18, owner-approved):** about 61 GiB freed (34 → 95 GiB free). Removed:
  - the discarded video models (Wan2.2 q8, LTX-2.3 q4, FastWan) and their lab environments (`venv-ltx`, `ltx-2-mlx`, `mlx-video`);
  - Gemma 3 12B from the Hugging Face cache;
  - puppet prototypes v1–v5 (v6 kept);
  - the uv cache;
  - `pipeline cleanup --apply --yes`.

  FLUX.2 klein, BiRefNet, Maya2, Whisper and `models/` are kept.

## 31. YouTube long-form (2026-11-18): architecture and plan
- **Full design:** `docs/LONGFORM_ARCHITECTURE.md`. It covers:
  - vision, architecture diagram and components;
  - agent jobs, execution order with gates, story shape and word budgets;
  - wide visual design with rig tiers, sound, YouTube publishing and long-form analytics;
  - per-part timeline, build plan L1–L12, risks and owner actions.
- **Built and tested:** L1–L3 (format switch, format-aware lint and QA, wide cards).
- **Dashboard (2026-11-18):** long videos now have their own place in the dashboard.
  - New `/long` page, reached from Home and Progress: each Kanda's Part 1 and Part 2 against the plan in `profiles/longform.json`, with status, languages and length.
  - An "About this long video" card on the episode page: format and target, length per language (from the video or the script estimate), chapters, and the puppet scene counts from `rig.json`.
  - Results put long videos in their own section; long videos don't count toward the Shorts episode goal; labels read "Bala Kanda · Part 1".
  - A **Puppets** step for every engine-v3 video (Ep10 onward), done once `<lang>/rigqa/summary.json` passes.
  - Tests: `tests/test_dashboard_long.py`.
- **Next:**
  - L4, L5 and L12, then the Bala Kanda Part 1 scripts to G1.
  - Then L6–L9 (owner A/B for music, L7) before production.
  - L10 before the first long-form G3.

## Progress log
| Date | Work | Decisions |
|---|---|---|
| 2026-11-28 | Regenerated C0019 scenes 1, 7–9 and 11 in English; visual check rejected scene 1 (three figures, three bowls) | No cache sync or render; revised scene-1 prompt and fresh G1 required |
| 2026-11-28 | Revised the scene-1 prompt for a solo Bhagiratha and five-bowl row; lint and four-language visual parity pass | 12:23 G1 is stale for the new hashes; owner must record fresh G1 before retrying |
| 2026-11-28 | Final approved English image run completed; scene 1 and scenes 7–9/11 failed visual review | Opening has extra figures and caption overlap; lotus/ray safe zones and scene-11 ember count/placement still fail; no sync or render; G1 must be renewed after prompt edits |
| 2026-11-28 | Owner approved the prior revised scripts/prompts in chat; G1 was recorded at 12:23 IST | The subsequent opening image failed visual review; a new prompt now awaits G1 |
| 2026-11-28 | Revised opening and safe-zone visual prompts after inspecting generated images; lint and four-language visual parity pass | Previous 21:11 G1 is stale; fresh owner approval required before another image run |
| 2026-11-28 | Refreshed approved voices; regenerated changed English images, then rejected the opening still (fire bowls are overhead rather than on the ground) | No cache sync or render; prompt revision requires fresh owner G1 before more image generation |
| 2026-11-27 | Owner recorded fresh G1 for en/hi/te/mr at 21:11 IST | Start voice/image refresh sequentially; previous assets and QA are stale; G2 remains owner-only |
| 2026-11-27 | Creative director revised visual prompts in scenes 1, 7–9, 10, 11; `pipeline lint C0019` passes | Current G1 hashes recorded above; prior approvals and renders are stale; owner approval required before production |
| 2026-11-27 | Scriptwriter shortened all four hooks and Telugu narration; lint passes | English short-form hook is 28/30 on project rubric; separate long-hook scorer is advisory; Marathi scene 9 unchanged pending native listening; visual revisions next |
| 2026-11-27 | Five-fire opening rig passed QA; all four renders regenerated; automated reports #249–#252 WARN; independent review confirmed corrected opening and scored all languages | Safe-zone/layout, hook and Telugu-duration fixes requested; Marathi scene 9 native listen pending; candidate script revisions underway; G2 owner-only |
| 2026-11-27 | Five freestanding ground-fire composition prepared; parity and lint pass | 17:19 G1 stale; await owner approval before generation |
| 2026-11-27 | Owner chose one more prompt change: five freestanding ground fires, arms joined overhead | Creative director revising; seed stays 19017; await G1 before generation |
| 2026-11-27 | New composition generated five flames but four arms | Rejected; pause before another prompt or manual edit |
| 2026-11-27 | New side-profile composition prepared; parity and lint pass | 17:15 G1 stale; await owner approval before generation |
| 2026-11-27 | Owner chose new composition after seed 19017 still showed 3 arms/3 flames | Creative director revising; seed stays 19017; await G1 before generation |
| 2026-11-27 | Approved seed 19017 retry still has 3 flames and 3 arms | Rejected; pause for owner choice of a new composition or manual correction |
| 2026-11-27 | Owner chose one controlled seed retry; scene 0 seed changed to 19017 across all languages | Same prompt; pending G1 reapproval before generation |
| 2026-11-27 | Latest approved prompt, seed 19001, generated 3 flames and 3 arms | Rejected; pause before further seed or art changes |
| 2026-11-27 | Final prompt revision prepared; character reference checked; lint passes | 17:02 G1 stale; await owner approval before image generation |
| 2026-11-27 | Shortened prompt generated without token warning; output has 3 flames and 3 arms | Rejected; creative director revising; do not generate or sync caches until approved |
| 2026-11-27 | Second opening image has five flames but three arms; scene-0 prompt shortened and lint passes | Previous G1 hashes stale again; await owner approval before generation |
| 2026-11-27 | Final opening visual prompt synced across all languages; lint passes → awaiting owner G1 reapproval | Current hashes changed; last generated image is rejected; no cache sync or rerender |
| 2026-11-27 | Scene-1 visual prompt synchronized across en/hi/te/mr; lint passes → awaiting owner G1 reapproval | Current G1 hashes changed; no image/video regenerated; owner must approve before production resumes |
| 2026-11-27 | Reviewer follow-up confirmed safe-zone warnings are visually acceptable; opening still fix exposed visual-parity lint failure across languages | Creative director synchronizing the revised scene-1 prompt; no regeneration until updated G1 is approved |
| 2026-11-27 | Independent reviewer completed C0019 G2 review → creative director fixing the opening flame-count mismatch | Other safe-zone/duration/ASR items are for inspection and owner waiver; no G2 or publishing approval |
| 2026-11-27 | C0019 automated video QA complete (reports #245–#248 WARN) → independent Visual/Audio QA in progress | Speaker consistency passes all; Telugu 56.33s outside target; safe-zone warnings and one Marathi ASR warning need review; G2 remains with owner |
| 2026-11-27 | C0019 all four videos rendered after image/rig completion → automated video QA pending | rig QA passed; G2 remains with owner |
| 2026-11-27 | C0019 G1 approved; voice generation and audio-only QA completed in en/hi/te/mr → English image generation running | Hindi scene 9 and Marathi scene 7 regenerated; speaker consistency passes in all four; te/mr remain unreviewed-language |
| 2026-11-27 | C0019 Episode 17 research, strategy, visual direction and scripts en/hi/te/mr completed; lint and Story QA complete → owner approved G1 in chat | Telugu/Marathi scene 11 now narrates Brahma's departure (1.42.25); te/mr remain unreviewed-language; gate record must be written from the owner's shell before voice production |
| 2026-11-15 | Pilot C0002 stages 1–4 (research, audience, strategy, hooks + scripts EN/HI) → stopped at G1 | Topic B chosen with evidence; Hindi written originally; Rama shown from behind; Brahma symbolic rule kept |
| 2026-11-15 | Built foundation (§19) | Keep existing engines; add a thin `pipeline/` layer + SQLite; agents for judgement, Python for deterministic steps; no third-party skills installed; macOS voices excluded (licence); slot experiments instead of fixed posting times |
