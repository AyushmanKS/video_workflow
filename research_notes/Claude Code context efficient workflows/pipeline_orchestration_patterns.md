# Pipeline orchestration patterns for token-efficient Claude Code / Agent SDK media pipelines (late 2026)

Context for the writer: the target pipeline is research → per-language scripts → TTS → image gen → rig/animation QA → render → automated QA → human gates (G1/G2/G3) → publish YT/IG → analytics report → cleanup. Today one interactive session runs for days at 430–530k context, polls renders, reads hundreds of frames, and runs many small shell commands. Hard constraint: zero cost (no paid APIs).

## 1. Headless `claude -p` per step / Agent SDK scripts / cron-launchd-CI orchestration: patterns, state passing, cost bounding

### Takeaway
`claude -p` and the Agent SDK give everything needed to run one bounded model call per pipeline step (JSON output with `total_cost_usd`, `--json-schema` structured output, `--max-budget-usd`, `--allowedTools`, `--resume <session_id>`), but since June 15 2026 programmatic use (`-p`, Agent SDK) no longer draws on subscription limits; it draws on a separate monthly credit equal to the plan fee, then bills at API rates. Under a zero-cost rule, headless runs must be few, small and hard-capped, while the bulk of the work stays in plain code.

### Cited Findings
- `claude -p "<prompt>" --allowedTools "Read,Edit,Bash"` runs non-interactively. It exits 0 on success and non-zero on failure, so scripts can branch on the exit status. — [Claude Code headless docs](https://code.claude.com/docs/en/headless)
- `--output-format json` returns `result`, `session_id` and metadata. The payload "includes `total_cost_usd` and a per-model cost breakdown, so scripted callers can track spend". A resumed run reports the conversation's whole total. — [headless docs](https://code.claude.com/docs/en/headless)
- `--json-schema '<schema>'` with `--output-format json` puts schema-conforming output in `structured_output`. If the run ends without valid output, the field is absent, so check for it. This is a natural JSON handoff between pipeline steps. — [headless docs](https://code.claude.com/docs/en/headless)
- To capture a session and resume it later: `session_id=$(claude -p "Start a review" --output-format json | jq -r '.session_id')`, then `claude -p "Continue that review" --resume "$session_id"`. `--resume` also accepts the path to a transcript `.jsonl` file. — [headless docs](https://code.claude.com/docs/en/headless)
- `--bare` skips auto-discovery of hooks, skills, subagents, plugins, MCP servers, auto memory and CLAUDE.md, so each run starts with less context. It is "recommended mode for scripted and SDK calls" and will become the `-p` default. Bare mode does not read OAuth or the keychain: it needs `ANTHROPIC_API_KEY` (a paid API key). It also disables hooks and background tasks. Context is added explicitly with `--append-system-prompt-file`, `--settings`, `--mcp-config` and `--agents`. — [headless docs](https://code.claude.com/docs/en/headless)
- Permission handling for unattended runs: `--permission-mode` (`auto`, `dontAsk`, `acceptEdits`), and `--permission-prompts none` (v2.1.259+) denies anything that would prompt, so a scheduled job never hangs. — [headless docs](https://code.claude.com/docs/en/headless)
- `--max-budget-usd` caps a run. When the cap is reached, Claude Code stops the remaining background work. — [headless docs](https://code.claude.com/docs/en/headless)
- In the Agent SDK, when `max_budget_usd` (Python) or `maxBudgetUsd` (TS) is exceeded, the run returns a result with subtype `error_max_budget_usd`. The budget counts only the call's own spend, not totals restored on resume. `total_cost_usd` is a client-side estimate, "not authoritative billing data". `model_usage` gives a per-model breakdown that includes subagents, whereas `usage` excludes subagent tokens. — [Agent SDK cost tracking](https://code.claude.com/docs/en/agent-sdk/cost-tracking)
- A community example notes spend can overshoot the budget by about one API call; one third-party SDK calls it a soft cap checked between turns. (Unverified for the official SDK.) — [search summary of SDK examples](https://git.joshthomas.dev/mirrors/claude-code-sdk-python/src/branch/main/examples/max_budget_usd.py)
- `max_turns` is the turn-limit option. Docs differ on whether it counts tool-use turns only or all turns. — [skills.sh agent SDK summary](https://skills.sh/leonvillamayor/skill-claude-agent/claude-agent-sdk) (secondary; check against the Python reference)
- **Billing change (important for zero-cost):** Anthropic said, "Starting June 15, programmatic usage gets its own dedicated budget instead… Your subscription limits don't change, they're now reserved for interactive use." The programmatic pool (Agent SDK, `claude -p`, third-party tools) gets a monthly credit equal to the subscription fee, which must be claimed and does not roll over. Beyond it, usage bills at API rates if extra usage is enabled; otherwise it appears to stop. — [The Register, 2026-05-14](https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748); amounts ($20 Pro / $100 Max 5x / $200 Max 20x) from [dev.to (third-party)](https://dev.to/muhammad_moeed/claude-agent-sdk-cost-tracking-what-to-do-before-june-15-2026-2dl9) and [The Decoder](https://the-decoder.com/claude-subscriptions-get-separate-budgets-for-programmatic-use-billed-at-full-api-prices/?cmpscreencustom=1). UNVERIFIED against a primary Anthropic help-center page. Sources also conflict on whether GitHub Actions is included.
- Prompt caching: on a subscription within included usage, your own turns get a 1-hour cache TTL automatically. API-key runs default to 5 minutes, so many short headless sessions spaced more than 5 minutes apart pay full input price each time. `ENABLE_PROMPT_CACHING_1H` or `CLAUDE_CODE_PROMPT_CACHE_TTL` changes this. — [Agent SDK cost tracking](https://code.claude.com/docs/en/agent-sdk/cost-tracking)
- In `-p` runs, background commands have a time limit: 10 minutes by default for a text prompt, 30 minutes otherwise, up to 2 hours with `timeout`. `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` raise these. A long render should therefore not run inside a `-p` session at all. — [Tools reference](https://code.claude.com/docs/en/tools-reference)

### Inferences
- For this project, the cheapest architecture is a plain Python state machine (the existing `python -m pipeline` CLI plus a status file per content ID) run by launchd or cron, or by the owner. It calls Claude only for judgment steps: script writing per language, review scoring, creative prompts and metadata. Each call is a separate `claude -p` with `--output-format json --json-schema … --max-budget-usd X --allowedTools <narrow list>`. The parsed `structured_output` is written to `content/<ID>/<step>.json`, and `total_cost_usd` is appended to a ledger.
- Because `-p` now draws on a separate (finite) credit, zero cost means keeping the monthly sum of `total_cost_usd` under the included credit. Alternatively, run the judgment steps from a short interactive session that reads compact handoff files, since interactive usage stays on the subscription limits. The cost ledger makes this auditable.
- Avoid `--bare` unless an API key exists, because it bypasses the subscription login. A practical alternative is non-bare mode with a small project CLAUDE.md, or a dedicated `--append-system-prompt-file` per step.
- Resume (`--resume`) only when a step truly needs prior reasoning. Fresh sessions with file handoffs keep the context per step small (each step reads only `script.json`, `review.json` and so on).

### Gaps
- No primary Anthropic page fetched that states the exact credit amounts, the claim process, or whether GitHub Actions is in the programmatic pool.
- No source found that gives the exact semantics of `max_turns` in the current Python SDK.
- No benchmark found that compares the token cost of a per-step `-p` against one long session for a media pipeline.

## 2. Deterministic-first design: code as executor, model as reviewer/judge

### Takeaway
Anthropic's own guidance is to prefer "workflows" (predefined code paths) over autonomous agents, add programmatic gates between LLM steps, and use evaluator-optimizer loops only where criteria are clear. Rendering, TTS, image generation, linting, QA metrics, publishing and cleanup are deterministic and belong in code. The model is reserved for writing and judging.

### Cited Findings
- Workflows are "systems where LLMs and tools are orchestrated through predefined code paths"; agents "dynamically direct their own processes". Anthropic recommends "finding the simplest solution possible, and only increasing complexity when needed". Agentic systems trade latency and cost for performance. — [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- Prompt chaining with programmatic "gates" between steps keeps the process on track. Evaluator-optimizer (one call generates, another evaluates) fits when evaluation criteria are clear. — [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- Agents suit open-ended problems where the steps cannot be predicted. Their autonomy brings "higher costs and the potential for compounding errors". — [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- Context engineering for long-horizon agents uses these techniques:
  - **Compaction:** summarize the conversation and restart from the summary.
  - **Tool result clearing:** "one of the safest lightest touch forms of compaction".
  - **Structured note-taking:** notes are "persisted to memory outside of the context window".
  - **Sub-agents with clean context windows:** each returns a condensed summary.
  - **Just-in-time retrieval:** keep lightweight identifiers such as file paths and load data only when needed.

  — [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Claude Code itself can be used as a linter or reviewer inside a build script, for example by piping `git diff main` into `claude -p "you are a typo linter…"`. Piping input means Claude needs no Bash permission to read it. — [headless docs](https://code.claude.com/docs/en/headless)
- Open-source shorts pipelines follow the same shape. An LLM writes the script, while TTS, image generation and FFmpeg assembly are plain code:
  - [MoneyPrinterTurbo](https://docsearch.algolia.com/mcp/docs/repo/harry0703/moneyprinterturbo): WebUI, API and CLI, with multiple LLM providers.
  - [Pixelle-Video](https://docsearch.algolia.com/mcp/docs/repo/ath-maas/pixelle-video): supports Ollama local LLMs.
  - [OpenShorts](https://github.com/mutonby/openshorts): MIT licence; FFmpeg assembly; publishes to YT, IG and TikTok.
  - [faceless-youtube-agents](https://github.com/yashaiguy-dev/faceless-youtube-agents): a small pipeline designed to be driven by coding agents like Claude Code.
  - [auto-yt-shorts](https://github.com/marvinvr/auto-yt-shorts).

  Maintenance status in 2026 was not verified.

### Inferences
- Map each stage to code or model:

  | Stage | Code (no tokens) | Model call |
  |---|---|---|
  | Research | Fetch the verse text | Summarize it once into a cached `research.json` |
  | Scripts per language | `pipeline lint` | One `-p` call per language, output schema-validated |
  | TTS | All of it | None |
  | Images | Generation | Creative prompts are a model step; the visual checks are covered in §4 |
  | rig-qa | All of it | None |
  | Render | All of it | None |
  | Automated QA | Audio LUFS, duration, speaker consistency, frame metrics | Only borderline items go to the reviewer |
  | Gates | Notification plus a decision file | None |
  | Publish | All of it (only after recorded approval) | None |
  | Analytics, PDF report, cleanup | All of it | Optionally, a single call to write the insights narrative from aggregated JSON |

- "Agent as reviewer, code as executor" here means the reviewer subagent or `-p` call receives a compact QA JSON plus a contact sheet, and returns `{pass, fixes[]}`. Code applies regenerations.

### Gaps
- No published case study found that quantifies the token savings of moving a video pipeline from an interactive agent to deterministic orchestration.

## 3. Waiting on long jobs without polling

### Takeaway
Never sleep-poll inside an agent turn. Run renders as detached OS processes, and let them signal completion by writing a status file plus a notification (desktop, Telegram or ntfy). In interactive Claude Code, use `run_in_background` (one completion notification) or `Monitor` (one event per output line), with output filtered to milestones. Async hooks with `asyncRewake` can wake Claude only on failure.

### Cited Findings
- **Background commands.** `run_in_background: true` starts a command as a background task. Claude continues and is notified when it exits. In a local interactive session there is no time limit on background commands. — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- **Monitor tool.** It "lets Claude watch something in the background and react when it changes, without pausing the conversation". Each output line of the watch script is fed back to Claude, so a script that prints only on state changes costs few tokens.
  - Every watch has a deadline: 5 minutes by default, 30 minutes at most, and 10 minutes in `-p` runs.
  - Claude gets one notice at the deadline.
  - Monitor can also consume WebSocket events instead of polling.

  — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- When a foreground command times out, it moves to the background instead of stopping, "unless the command starts with `sleep`". — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- **`-p` runs wait for background work.** A `claude -p` run waits for background commands the main conversation started. Idle waiting ends after a 10-minute cap (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`). If `--max-budget-usd` is reached, the run stops the background work. — [headless docs](https://code.claude.com/docs/en/headless)
- **Hooks.**
  - Events include `Stop`, `SubagentStop`, `Notification`, `TaskCompleted`, `FileChanged`, `SessionStart` and `PreCompact`.
  - `async: true` runs a hook in the background. `asyncRewake: true` "runs in the background and wakes Claude on exit code 2". Stderr is shown to Claude as a system reminder, so it can react to "a long-running background failure".
  - A `Stop` hook can run any command when a turn ends, for example logging or notifying.
  - `terminalSequence` desktop notifications work only in interactive sessions.

  — [Hooks reference](https://code.claude.com/docs/en/hooks)
- A `PushNotification` tool sends a desktop notification, and a phone push via Remote Control or in a cloud session. — [Tools reference](https://code.claude.com/docs/en/tools-reference)

### Inferences
- The render runs as a detached process (`nohup python -m pipeline produce <ID> … &` or a launchd job). When it finishes, it writes `content/<ID>/status.json` and sends a notification, through macOS `osascript` or a free Telegram bot message.
- The agent session is closed during the render, so it uses no context at all. The next session or `-p` step starts from `pipeline status`.
- If an interactive session must wait, use one `run_in_background` call, or a Monitor whose script prints only milestone lines (for example, `python -m pipeline progress <ID> --oneline` every 3–5 minutes and only when it changes). This replaces repeated manual polling commands, each of which adds a tool call and its output to context.
- The project's rule of a progress update every 3–5 minutes could be met by the progress script itself pushing to the owner (Telegram or notification), rather than the model relaying it.

### Gaps
- No source measuring the token cost of Monitor events against manual polling was found.
- `FileChanged` hook semantics (which paths, and whether it can wake an idle session) were not read in detail.

## 4. Visual QA with fewer tokens

### Takeaway
Claude bills images by 28×28-pixel patches, and downscales to a cap: 1,568 long edge and about 1.5k tokens on the standard tier; 2,576 px and up to 4,784 tokens on Claude 4.7+ high-res models. Hundreds of full-resolution frames are therefore very expensive. Run cheap deterministic metrics first (decode and resolution checks, pHash or SSIM for near-duplicates or frozen frames, CLIP image–text score against the prompt). Show the model only flagged items, as downscaled contact sheets, and cache its text verdicts.

### Cited Findings
- Image cost is `⌈width/28⌉ × ⌈height/28⌉` visual tokens. — [Claude Vision docs](https://platform.claude.com/docs/en/build-with-claude/vision)
- Resolution tiers:

  | Tier | Models | Max long edge | Max visual tokens |
  |---|---|---|---|
  | High-resolution | Claude 4.7 and later | 2,576 px | 4,784 |
  | Standard | All other models | 1,568 px | 1,568 |

  — [Claude Vision docs](https://platform.claude.com/docs/en/build-with-claude/vision)
- Example costs:
  - 1000×1000 = 1,296 tokens on either tier.
  - 1920×1080 = 1,560 tokens on standard and 2,691 on high-res.
  - 3840×2160 = 4,784 on high-res.
  - "High-resolution images can use up to roughly three times more visual tokens… downsample images before sending to control token costs."

  — [Claude Vision docs](https://platform.claude.com/docs/en/build-with-claude/vision)
- More than 20 images in one request triggers a stricter per-image dimension limit. Keep each image ≤3,000 px, or use 20 or fewer images per request. — [Claude Vision docs](https://platform.claude.com/docs/en/build-with-claude/vision)
- Contact sheets: an FFmpeg filter chain like `fps=1/10,scale=320:-1,tile=4x3` turns a video into one tiled image. A keyframe `select` filter needs `-vsync vfr` to avoid duplicate frames. The `thumbnail` filter picks a representative frame per batch. — [techearl ffmpeg contact sheet](https://techearl.com/ffmpeg-contact-sheet-preview); [Baeldung](https://www.baeldung.com/linux/generate-video-thumbnails-gallery)
- An agent skill packs selected frames into one tiled contact sheet to save vision tokens, with the caveat that small text may become illegible. — [mthines video-analyser skill](https://tessl.io/registry/skills/github/mthines/agent-skills/video-analyser)
- Pre-filter thresholds from the literature:
  - pHash Hamming distance ≤8 flags near-duplicates. — [LAION-2B de-dup paper](https://arxiv.org/pdf/2303.12733); [AdaFrame](https://arxiv.org/pdf/2610.19127)
  - CLIP/DINO cosine similarity ≥0.93 flags semantic duplicates. — [AdaFrame](https://arxiv.org/pdf/2610.19127)
  - Multi-hash vote: 2 of 3 of pHash, dHash and wHash under 10. — [Pixelis](https://arxiv.org/pdf/2603.25091)
  - A CLIP image–text similarity filter drops images that don't match their prompt. — [Sanity check for AI-generated image detection](https://arxiv.org/pdf/2406.19435)

  These are other pipelines' thresholds; calibrate them on your own data.
- Vision token costs differ greatly across providers. The same JPEG measured 87 tokens on one provider and over 6,000 on another. — [Roboflow](https://blog.roboflow.com/image-token-cost-vlm/)

### Inferences
- Sample numbers for this project (my arithmetic, using the formula above):
  - **Full-res frame:** a 1080×1920 vertical frame is downscaled to the cap, about 1.5k tokens (standard) to about 4.7k (high-res) each. 300 frames would be about 0.45–1.4M tokens.
  - **Contact sheet:** a 4×4 sheet of 270×480 thumbnails is 1080×1920, about the cost of one frame, so the same check costs roughly 16× less.
  - **Small single image:** a single 384×683 thumbnail costs ⌈384/28⌉×⌈683/28⌉ = 14×25 = 350 tokens.
- Suggested cascade:
  1. Deterministic checks: decode, resolution, black or frozen frames via SSIM between consecutive frames, duplicate scenes via pHash, chalk-style colour-histogram drift, and face detection for the "stray faces" rule.
  2. Local CLIP score against the scene prompt, using a free open model on CPU or MPS.
  3. Only flagged scenes, plus one overview contact sheet per language, go to the model.
  4. Store the verdict text in `qa_visual.json`, keyed by the image hash, so re-runs skip unchanged images.
- Delegate the image review to a subagent (for example, the existing reviewer, on a cheaper model if quality allows) so that the images never enter the main context. Only the JSON verdict returns.

### Gaps
- No public benchmark of CLIP scores for chalk or line-art style images was found, so threshold calibration is needed.
- No source was found on how reliable Claude is at spotting defects in small tiles of a contact sheet.

## 5. Human-in-the-loop approval gates without a long-lived agent session

### Takeaway
The standard pattern is checkpoint, notify and resume. The pipeline persists its state, sends the approval request to a channel (Telegram inline buttons, Slack or chat), and exits. A small bot or handler records the decision in a durable store, and the next run reads the decision file. LangGraph's `interrupt()`/`Command(resume=…)` with a durable checkpointer is the framework version. With a status-file CLI, the same thing is a `gates.json` record.

### Cited Findings
- LangGraph `interrupt()` saves graph state via its persistence layer and "waits indefinitely until you resume execution". The resume value comes back through `Command(resume=…)`. A durable checkpointer such as Postgres lets the approval arrive from another process later. — [LangGraph interrupts docs](https://docs.langchain.com/oss/python/langgraph/interrupts.md)
- Practitioners note the gap: LangGraph has `interrupt()`, but you still need a surface that shows the interrupt to a reviewer and returns the decision. — [LangChain forum](https://forum.langchain.com/t/how-to-handle-async-manager-approval-hitl-while-still-allowing-user-interaction-in-langgraph/2422.md)
- Failure mode: an approval after a node rename can be silently dropped (reported on LangGraph 1.2.12). Keep gate identifiers stable. — [HackerNoon](https://hackernoon.com/agent-graph-engineering-part-7-why-langgraph-interrupt-can-fail-silently-in-production) (single secondary source)
- An open-source approval dashboard for LangGraph agents exists, which suggests this is a common need. — [LangChain forum](https://forum.langchain.com/t/human-in-the-loop-approval-dashboard-for-langgraph-agents-open-source-free-to-deploy/3616)
- Telegram pattern:
  - Inline keyboard buttons trigger a `CallbackQueryHandler`.
  - Call `query.answer()` (clients show a progress bar until you do), then `edit_message_text` to show the outcome.

  — [python-telegram-bot inlinekeyboard2 example](https://docs.python-telegram-bot.org/en/stable/examples.inlinekeyboard2.html)
- Approval-bot designs encode the request ID in `callback_data` (for example `apr:{request_id}:{option_index}`). — [astrid-telegram approval.rs](https://docs.rs/crate/astrid-telegram/0.1.0/source/src/approval.rs)
- Practitioners also recommend a DB or state file as the single source of truth, checking the item is still pending before recording a decision so double-clicks are idempotent. — [latenode community](https://community.latenode.com/t/how-to-start-a-new-conversation-handler-while-another-one-is-running-in-python-telegram-bot/21618) (community source)
- Claude Code's `PushNotification` reaches a phone via Remote Control or cloud sessions. — [Tools reference](https://code.claude.com/docs/en/tools-reference)

### Inferences
- For this project, G1, G2 and G3 can be a `gates.json` record per content ID, written by code: `{gate, status: pending|approved|rejected, artifacts, requested_at, decided_at, note}`.
  - The request goes out as a Telegram message (free Bot API) with the script text, a video file or path, and the G3 bundle, plus Approve, Reject and Comment buttons.
  - A tiny always-on python-telegram-bot process (or a launchd-run poller) writes the decision.
  - `pipeline` resumes from the next stage.
- **Governance caveat:** CLAUDE.md says agents never run `pipeline approve` or `publish` and that publishing happens only via the manual `/publish` skill, with approvals in chat. A bot-recorded approval would be a policy change that only the owner can authorize. The research supports it technically but does not change that rule.
- Rejection comments feed the next `-p` step as a small text file, so no session needs to stay open across the human wait, which can take hours or days.

### Gaps
- The Telegram `callback_data` 64-byte limit is from memory, not fetched.
- No Claude-specific (non-LangGraph) published example of chat-based gates was found.
- The privacy implications of sending media to Telegram were not researched.

## 6. Examples of AI content/video automation pipelines using LLMs efficiently

### Takeaway
Many open-source shorts generators share a deterministic core (LLM script → TTS → visuals → FFmpeg → optional upload). Few document token efficiency explicitly. The projects most relevant to a Claude Code workflow are the ones designed to be driven by coding agents. None found applies the full gate, QA and analytics loop this project has.

### Cited Findings
- [OpenShorts](https://github.com/mutonby/openshorts): MIT licence; self-hostable; FFmpeg for subtitles and hooks; publishes to TikTok, IG Reels and YT Shorts.
- [faceless-youtube-agents](https://github.com/yashaiguy-dev/faceless-youtube-agents): narration plus FFmpeg 1920×1080 assembly and an optional private-draft upload. Designed for coding agents like Claude Code; small project (24 stars).
- [MoneyPrinterTurbo](https://docsearch.algolia.com/mcp/docs/repo/harry0703/moneyprinterturbo): prompt-to-short with TTS and subtitles; WebUI, API, CLI and agent interface.
- [Pixelle-Video](https://docsearch.algolia.com/mcp/docs/repo/ath-maas/pixelle-video): script, image gen, voice and music; supports Ollama local LLMs.
- [short-video-maker](https://unpkg.com/short-video-maker@1.3.0/README.md): an MCP/REST short video generator.
- [AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator): the LLM picks highlights; Whisper and FFmpeg do the rest.
- [auto-yt-shorts](https://github.com/marvinvr/auto-yt-shorts); [clip-pipe](https://github.com/Jee-vim/clip-pipe).
- dev.to write-ups:
  - [VidPipe](https://dev.to/htekdev/introducing-vidpipe-my-ai-video-editor-that-does-everything-435b)
  - [free self-hosted faceless pipeline](https://dev.to/nils44344/how-i-built-a-free-self-hosted-pipeline-that-auto-generates-faceless-youtube-shorts-3je4)
  - [topic-to-Short pipeline](https://dev.to/tsensei/i-open-sourced-an-ai-pipeline-that-turns-any-topic-into-a-youtube-short-e77)
- A Claude Code-driven "faceless shorts" factory (hassancs91) uses Remotion and ElevenLabs. ElevenLabs is paid, so it does not fit the zero-cost rule. — from search summary; repo not fetched

### Inferences
- The pattern common to all of these supports the deterministic-first design: the LLM is one step, not the orchestrator.
- This project's own `python -m pipeline` CLI already has that structure. The waste comes from the interactive session acting as scheduler, poller and frame inspector, not from missing tooling.

### Gaps
- Maintenance status, licences and actual code of most repos were not verified.
- No repo was found that documents its per-video token or credit cost.
