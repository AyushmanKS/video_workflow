# Open-source tools and workflow frameworks for Claude Code token efficiency (as of 2026-11-30)

Repo stats below were pulled live with `gh api repos/<owner>/<repo>` on 2026-11-30 (stars, last push, license). "Self-reported" means the number comes from the project's own README or benchmark and has not been independently reproduced.

## Usage and cost tracking (ccusage, Claude-Code-Usage-Monitor and similar)

### Takeaway
ccusage (19.7k stars, pushed 2026-11-30, MIT) is the standard zero-cost tracker: it reads local Claude Code logs and reports daily/weekly/monthly/session/5-hour-block usage with cache-read and cache-write tokens split out. Claude Code itself now ships `/usage` with per-skill, per-subagent, per-MCP attribution, a prompt-cache line and fix recommendations, which is the most direct waste finder for a subscription user.

### Cited Findings
- ccusage: repo moved to `ccusage/ccusage`; 19,676 stars, last push 2026-11-30, MIT; description "npx ccusage" — [GitHub](https://github.com/ccusage/ccusage)
- ccusage reports: `daily`, `weekly`, `monthly`, `session`, `blocks` (Claude Code 5-hour billing windows), `statusline` (beta); Codex support (`ccusage codex daily`); `--offline` uses cached pricing; pricing comes from a pinned LiteLLM pricing file; cache-creation and cache-read tokens tracked separately; run with `npx ccusage@latest` / `bunx ccusage` — [GitHub README](https://github.com/ccusage/ccusage)
- ccusage analysis runs locally; Homebrew formula exists — [Homebrew](https://formulae.brew.sh/formula/ccusage), [ccusage docs](https://raw.githubusercontent.com/ryoppippi/ccusage/main/docs/guide/index.md)
- Name collision: a different PyPI package also called `ccusage` fetches rate limits from Anthropic's API; install from npm/brew, not PyPI — [PyPI](https://pypi.org/project/ccusage/)
- Claude-Code-Usage-Monitor (`claude-monitor`): 8,822 stars, last push 2026-07-05 (about 5 months stale), MIT. Real-time terminal view of tokens, messages and cost per 5-hour window, burn rate and forecasts; reads local JSONL; prefers official `rate_limits` from the statusline hook when fresh; install `uv tool install claude-monitor`, Python 3.9+ — [GitHub](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor)
- Monitor accuracy caveats: Pro/Max5/Max20 limits (19k / 88k / 220k tokens) are "fixed local estimates, not official numbers"; Team limits unverified; Custom plan uses P90 of the last 192 h; a "95% accuracy" claim has no stated methodology — [GitHub](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor)
- Other trackers found: phuryn/claude-usage (2,333 stars, last push 2026-07-10, local dashboard); soulduse/ai-token-monitor (367 stars, macOS menu bar, pushed 2026-11-22); serkankorkut/tokenmeter (27 stars, cost per prompt and cache misses from local logs); a2d2-dev/claude-top (21 stars, TUI) — [GitHub search](https://github.com/search?q=claude+code+token&type=repositories)
- Statusline context meters: sirmalloc/ccstatusline (13,714 stars, pushed 2026-11-30, MIT) and Owloops/claude-powerline (1,184 stars, pushed 2026-11-29, MIT) — [ccstatusline](https://github.com/sirmalloc/ccstatusline), [claude-powerline](https://github.com/Owloops/claude-powerline)
- Built-in: `/usage` Session block shows input/output/cache-read/cache-write per model; a `Prompt cache (main)` line shows share of input from cache, misses and likely cause (v2.1.251+/v2.1.260+); on subscription plans it attributes recent usage to skills, subagents, plugins and individual MCP servers and lists recommendations covering at least 10% of usage (e.g. "Trim CLAUDE.md · 49k tokens per request"), with `f` to apply some fixes (v2.1.305+); `d`/`w` toggles 24 h / 7 days — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- Built-in `/insights` writes an HTML report of friction points across up to 200 recent sessions (it costs tokens itself) — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official docs list why usage climbs in long sessions: full context resent each request (cached), cache misses after idle longer than cache TTL, session-scoped scheduled tasks (`/loop`) firing while idle, subagents and workflows, agent teammates, and `/compact` itself being a large request ("`/clear` costs nothing") — [Claude Code docs](https://code.claude.com/docs/en/costs)

### Inferences
- For finding waste, the order of use is: `/usage` attribution and cache line (built-in, zero install) → `ccusage session`/`blocks` for history across days → a statusline meter for live context %. Claude-Code-Usage-Monitor adds burn-rate forecasting but is less actively maintained and its plan limits are guesses.
- All third-party trackers price at list API rates; on a subscription the dollar figures are notional, but token and cache-miss breakdowns are still the useful signal.

### Gaps
- No independent validation of ccusage's token totals versus Anthropic's own accounting was found.

## Output-trimming / compression tools and hooks

### Takeaway
The biggest, best-maintained zero-cost levers are input-side: RTK (Bash output filter, Apache-2.0 core) and context-mode (sandbox + FTS index for large tool output, ELv2 source-available). Output-style tools like caveman shrink the model's prose, which independent analysis puts at only ~0.6–2.5% of billed tokens, so their effect on the bill is small. A hand-written PreToolUse hook (official docs example) gives most of RTK's benefit for a fixed set of commands with no dependency.

### Cited Findings
**RTK (Rust Token Killer)**
- rtk-ai/rtk: 88,296 stars, last push 2026-11-30, Apache-2.0 (some components BUSL-1.1); "CLI proxy that reduces LLM token consumption by 60-90% on common dev commands. Single Rust binary" — [GitHub](https://github.com/rtk-ai/rtk)
- Mechanism: `rtk init -g` registers a hook that rewrites shell commands (`git status` → `rtk git status`); 100+ commands (git, gh, cargo, npm, pytest, ruff, docker, kubectl, ls/tree/grep/rg…); built-in Read/Grep/Glob pass through untouched; "never blocks" (raw output on filter failure), exit codes preserved, "never worse"; truncated output points to where the full version is; `rtk bypass <cmd>`; telemetry off by default — [GitHub README](https://github.com/rtk-ai/rtk)
- Savings (self-reported): demo 93.3% on 2 commands; `cargo test` 94.2%, `ls` 82.3%; README itself notes "a cut in command output is not a cut in total cost" and its pipeline benchmark "cuts total cost by 20.2%"; tokens estimated as bytes/4 — [GitHub README](https://github.com/rtk-ai/rtk)
- `rtk gain` (savings history, `--graph`, `--daily`, JSON), `rtk discover` (missed opportunities) — [GitHub README](https://github.com/rtk-ai/rtk)
- Independent: one 30-minute session reported ~118,000 → 23,900 tokens (80%) — [Pillitteri comparison, 2026-07-11](https://pasqualepillitteri.it/en/news/7881/caveman-rtk-pxpipe-headroom-claude-code-tokens), [learnAIDoc wiki](https://weihaoqu.github.io/learnAIDoc/wiki/claude-code-token-costs-rtk/); contrasting HN anecdote: rtk saved $4.96 on a $926 bill, and the commenter noted 60–90% claims do not address accuracy — [HN coverage via search summary](https://hn.svelte.dev/item/47096937) (unverified; the thread itself was not read directly)
- Risks: `cargo install rtk` from crates.io installs an unrelated "Type Kit"; verify with `rtk gain`. Paid RTK Pro is promoted in README — [GitHub README](https://github.com/rtk-ai/rtk)

**context-mode**
- mksglu/context-mode: 34,622 stars, last push 2026-11-30; license Elastic License 2.0 (source-available, free incl. at work; cannot be resold as hosted service) — [GitHub](https://github.com/mksglu/context-mode)
- Mechanism: `ctx_execute`/`ctx_batch` run commands and return only printed results; output indexed into SQLite FTS5 (BM25 + trigram, RRF merge) and queried with `ctx_search`. PreToolUse hook blocks WebFetch, curl/wget, build commands, full-file Read >16,384 B and `cat`/`tail` dumps and names the ctx_* replacement; PostToolUse replaces output >4,096 B with a pointer. After compaction a ≤2,048 B state block can be restored with `ctx_resume` — [GitHub README](https://github.com/mksglu/context-mode)
- Savings (self-reported, macOS arm64, 2026-11-01, median of 5 runs): median 99.4% byte reduction on 36 rows with ≥10 KB raw output; a debugging session 281,261 B → 3,266 B; hook overhead 7.5–12.3 ms. Hook-enforced routing ~98% vs ~60% with instructions only — [GitHub README](https://github.com/mksglu/context-mode), [Better Stack guide](https://betterstack.com/community/guides/ai/context-mode-mcp/)
- Install: `claude plugin marketplace add mksglu/context-mode` then `claude plugin install context-mode@context-mode`; Node ≥24.15; `/ctx-stats`, `/ctx-doctor`. "Sandbox" is not a security boundary — code runs on host with user's files/network — [GitHub README](https://github.com/mksglu/context-mode)
- Several npm mirrors exist under other names; install only from mksglu — [Socket](https://socket.dev/npm/package/context-mode)

**caveman**
- JuliusBrussee/caveman: 123,887 stars, last push 2026-11-30, Apache-2.0. Now a skill + local proxy: "say less" terse style, "read less" (trim-2) tool-output trimming with originals on disk, plus Auto routing (needs free account, sends recent asks/replies to Caveman Cloud) — [GitHub](https://github.com/JuliusBrussee/caveman)
- Self-reported: whole sessions 42.9% cheaper (32 tasks, Sonnet 5.5, n=1 per task, 95% CI on cost 5.1–26.6%); 16.3% fewer input tokens, 57.2% fewer cache writes; the rules add ~1,160 input tokens; "say-less" only 3% vs a plain "Answer concisely" instruction — [GitHub README](https://github.com/JuliusBrussee/caveman)
- Risks: CLI telemetry ON by default (opt out `caveman telemetry off` / `DO_NOT_TRACK=1`); trimming keeps only lines the ask "appears to need" — [GitHub README](https://github.com/JuliusBrussee/caveman)
- Independent critique: output tokens are ~0.6–2.5% of a typical session's billed tokens; tests found 23% less output than vanilla but only 4% less than a three-word "be concise" prompt; 12% and ~20% in other tests; author on HN said real-world "closer to 20-30%"; net bill effect ~1–3% — [Implicator.ai, 2026-04-16](https://www.implicator.ai/caveman-claude-code-skill-cuts-output-20-your-bill-barely-notices-2/)

**Other compression tools**
- headroom: API-level reversible compression of tool output/logs/JSON; up to 60–95% on JSON, 15–20% on coding agents (reported); Python 3.10+, most involved setup — [Pillitteri comparison](https://pasqualepillitteri.it/en/news/7881/caveman-rtk-pxpipe-headroom-claude-code-tokens)
- teamchong/pxpipe (8,038 stars, pushed 2026-11-29): renders text context as PNG images to exploit image token pricing; 59–70% smaller requests claimed; WARNING exact recall of 12-char hex strings was 0/15 with Opus — silent confabulation of IDs/paths/numbers — [Pillitteri comparison](https://pasqualepillitteri.it/en/news/7881/caveman-rtk-pxpipe-headroom-claude-code-tokens), [GitHub search](https://github.com/search?q=pxpipe&type=repositories)
- alexgreensh/token-optimizer: 3,206 stars, pushed 2026-11-30; audits "ghost tokens" in config/skills/MCP/memory, compresses re-reads and command output via hooks, checkpoints state across compaction, 7-signal quality-decay score; author-reported 24.8M tokens saved (~8% of spent+saved) over 1,644 sessions; license PolyForm Noncommercial 1.0.0 (free for personal and tiny businesses <5 people and <$20k/month) — [GitHub](https://github.com/alexgreensh/token-optimizer)
- Read-once hook (blocks redundant file re-reads in a session): 60–90% Read-tool savings in the author's testing (self-reported) — [DEV Community](https://dev.to/boucle2026/7-ways-to-cut-your-claude-code-token-usage-elb)
- Official docs example: a PreToolUse hook on `Bash` that appends `2>&1 | tail -n 100` to test commands via `updatedInput`; docs also suggest hooks that grep logs for ERROR so "tens of thousands of tokens" become hundreds — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Caution: hyqibot/claude-code-token-free is built from leaked Claude Code source — avoid — [GitHub search](https://github.com/search?q=claude+code+token&type=repositories)

### Inferences
- For a pipeline with many shell commands (ffmpeg, python CLIs), RTK covers only commands it has filters for; ffmpeg/custom `python -m pipeline` output would need either an RTK custom filter, context-mode's `ctx_execute`, or a simple project hook / `--oneline` modes in your own CLI. The latter is zero-dependency and fits the "no extra tooling risk" profile.
- Image inspections are not reduced by any of these tools; pxpipe is the opposite direction (text-to-image) and is unsafe for exact values.
- context-mode is the most comprehensive (covers Read, WebFetch, Bash) but its hooks will block `cat`/`tail`/large Reads, which could interfere with existing agent prompts; trial in a branch first.

### Gaps
- No independent, controlled before/after study of context-mode in a real long session was found.
- RTK's handling of ffmpeg/Python-specific output was not verified.

## Workflow frameworks and their token profiles

### Takeaway
Most popular frameworks (SuperClaude, BMAD, spec-kit, ruflo/claude-flow) add context overhead (personas, commands, multi-agent docs) rather than reduce it; their token-saving claims are unmeasured. Spec-driven frameworks spend ~1/3 to >40% of tokens on spec creation. Only small, targeted patterns (dev-docs files, handoffs, lean CLAUDE.md) explicitly aim at efficiency.

### Cited Findings
- SuperClaude_Framework: 23,970 stars, pushed 2026-11-27, MIT, v4.3.1 (`pipx install superclaude`). Installs 30 slash commands, 20 agents, 7 modes incl. "Token-Efficiency" claiming "30-50% context savings", and up to 9 optional MCP servers claiming "30-50% fewer tokens" — no benchmark or methodology given; framework footprint not quantified — [GitHub](https://github.com/SuperClaude-Org/SuperClaude_Framework)
- claude-flow is now ruvnet/ruflo: 82,694 stars, pushed 2026-11-30, MIT; multi-agent swarms, vector RAG, federation — a token-heavy design by nature — [GitHub](https://github.com/ruvnet/ruflo)
- BMAD-METHOD: 55,952 stars, pushed 2026-11-30. By design gives each agent extensive context, "resulting in large prompt payloads and heavy token usage"; v6 added step-file architecture and document sharding to reduce tokens; one test put a full planning-to-implementation cycle at ~$200 — [asantos2000 blog: Limitations of BMAD](https://asantos2000.github.io/blog/post-3/), [developertoolkit.ai](https://developertoolkit.ai/en/ecosystem/frameworks/)
- Uvik benchmark (50 Python tickets): spec creation consumed roughly a third of tokens in several frameworks and >40% for BMAD — [Uvik](https://uvik.net/blog/spec-driven-development-benchmark/)
- github/spec-kit: 153,090 stars, pushed 2026-11-30, MIT. One comparison (GPT-5.2, not Claude Code) measured 181,040 tokens for Spec-Kit vs 91,729 for OpenSpec (+97%) — [Medium](https://medium.com/it-chronicles/is-your-safe-choice-burning-your-budget-1cfddf8782e4), [DEV: Spec Kit vs BMAD vs OpenSpec 2026](https://dev.to/willtorber/spec-kit-vs-bmad-vs-openspec-choosing-an-sdd-framework-in-2026-d3j)
- GWUDCAP/cc-sessions: 1,536 stars, last push 2025-12-17 (~1 year stale), MIT; "opinionated approach" with task files and hooks — [GitHub](https://github.com/GWUDCAP/cc-sessions)
- diet103/claude-code-infrastructure-showcase: 10,061 stars, pushed 2026-07-13, MIT; skill auto-activation hooks, agents, and the "dev docs" pattern (per-task plan/context/tasks files to survive /clear and compaction) — [GitHub](https://github.com/diet103/claude-code-infrastructure-showcase)
- drona23/claude-token-efficient: 6,228 stars, pushed 2026-06-16, MIT; a single CLAUDE.md that keeps responses terse (output-side only) — [GitHub](https://github.com/drona23/claude-token-efficient)
- shaven/golden-thread (27 stars, MIT): handoffs to fresh sessions "20–66% lower cost, 8 test runs" and MCP bulk-read wrapper "median 74% less context growth" — README gives no baseline or methodology for these headline figures; notes Claude Code already defers MCP tool schemas — [GitHub](https://github.com/shaven/golden-thread)
- hesreallyhim/awesome-claude-code: 59,099 stars, pushed 2026-11-30 — main curated index (context-mode was submitted as issue #829) — [GitHub](https://github.com/hesreallyhim/awesome-claude-code), [issue #829](https://github.com/hesreallyhim/awesome-claude-code/issues/829)
- Semantic code-search MCPs (zilliztech/claude-context 12,747 stars; oraios/serena 31,851 stars) reduce file reads for codebases but are code-oriented — [claude-context](https://github.com/zilliztech/claude-context), [serena](https://github.com/oraios/serena)

### Inferences
- For an existing, already-structured pipeline (own agents, skills, CLI, PROJECT_CONTEXT status files), adopting SuperClaude/BMAD/spec-kit/ruflo would add overhead and duplicate structure; none is recommended for token efficiency.
- The pipeline already resembles the dev-docs/handoff pattern (PROJECT_CONTEXT §22/§23, `pipeline status`); the gain is in keeping those files short and loading sections on demand.

### Gaps
- No Claude Code-specific, controlled token benchmark of SuperClaude's Token-Efficiency mode was found.

## Session-management practices from power users and official guidance

### Takeaway
The highest-impact, zero-install practices are: `/clear` between unrelated tasks, keep CLAUDE.md under ~200 lines and move workflow detail into on-demand skills, delegate verbose operations to subagents on cheaper models, prefer CLI over MCP, lower effort for mechanical work, and watch cache misses after idle gaps. Long-context performance degrades ("context rot"), so smaller contexts also improve quality.

### Cited Findings
- Official: `/clear` between unrelated tasks ("Stale context wastes tokens on every subsequent message"); `/rename` then `/resume`; custom `/compact` instructions or a "Compact instructions" section in CLAUDE.md — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: "Aim to keep CLAUDE.md under 200 lines"; move specialized workflow instructions to skills, which load on demand — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: Sonnet for most work, Opus for complex reasoning; `model: haiku` for simple subagent tasks; switching session to Opus also applies to subagents that inherit the model — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: delegate tests, docs fetching, log processing to subagents so verbose output stays out of main context, but subagent requests still count; agent teams use ~7x tokens in plan mode — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: MCP tool definitions deferred by default; CLI tools (`gh` etc.) still more context-efficient; disable unused servers via `/mcp`; check `/context` — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: thinking tokens billed as output; lower `/effort` for simpler tasks (thinking cannot be disabled on Opus/Sonnet/Haiku 5.5) — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: background usage from session recap, idle compaction, prompt suggestions, `/loop` tasks, goal check-ins — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Official: average ~$13 per developer per active day, $150–250/month; 90% under $30/active day (enterprise API-equivalent) — [Claude Code docs](https://code.claude.com/docs/en/costs)
- Context rot: Chroma's July 2025 report tested 18 LLMs; performance grows less reliable as input length grows, worse with distractors and low query–target similarity; NIAH underestimates the problem (note Chroma sells a vector DB) — [Chroma Research](https://trychroma.com/research/context-rot), [The Decoder](https://the-decoder.com/yet-another-study-finds-that-overloading-llms-with-information-leads-to-worse-results/)
- Harness overhead: a Systima measurement claimed Claude Code sends ~33k tokens before the user prompt vs ~7k for OpenCode; HN counterpoints: most is cached; subagent proliferation (7, 102, 415 subagents reported) is the real budget killer; parallel subagents launched together can miss the cache; a July release made the Explore subagent inherit the main model instead of always Haiku — [HN thread](https://hn.svelte.dev/item/48883275), [Systima blog](https://systima.ai/blog/claude-code-vs-opencode-token-overhead)
- Global config bloat: one user cut ~/.claude skills/agents/commands from 405 KB (~103k tokens est.) to 232 KB by moving 14 of 20 global skills into project scope and deleting unused agents ("44%", rough du-based estimate; progressive disclosure means not all loads each turn) — [DEV Community](https://dev.to/harivenkatakrishnakotha/how-i-cut-claude-codes-token-overhead-by-44-and-stopped-hitting-usage-limits-mid-session-3fkf)
- Hooks instead of CLAUDE.md rules: hooks run locally and cost no tokens, while CLAUDE.md costs tokens every turn — [Composio](https://composio.dev/content/ways-to-cut-token-consumption-in-claude-code), [cc-safe-setup guide](https://yurukusa.github.io/cc-safe-setup/token-optimization-guide.html)

### Inferences
- For a long-session content pipeline: one episode stage per session with a status/handoff file, `/clear` at stage boundaries rather than `/compact` (compaction is itself a large request), Haiku/Sonnet `model:` for mechanical agents (packager, lint-runners), and no `/loop` polling of progress while idle (each fire resends full context).
- Image inspections are expensive input; delegating them to subagents that return text verdicts keeps them out of the main context.

### Gaps
- No primary Reddit thread was read directly (search tools returned secondary coverage); community claims above are cited through blogs/HN mirrors.

## Measured case studies (before/after)

### Takeaway
Credible measurements cluster at 15–45% total-cost reduction for input-side tools in controlled runs, versus 60–99% headline numbers that measure only the filtered output stream. Output-only tools move the bill ~1–3%.

### Cited Findings
- RTK pipeline benchmark: total cost −20.2% (vs 60–90% on command output) — [rtk README](https://github.com/rtk-ai/rtk)
- RTK 30-min session: ~118k → 23.9k tokens (−80%), single session — [Pillitteri](https://pasqualepillitteri.it/en/news/7881/caveman-rtk-pxpipe-headroom-claude-code-tokens)
- caveman whole-session: −42.9% cost (32 tasks, n=1 each, CI 5.1–26.6% on cost savings stated) — [caveman README](https://github.com/JuliusBrussee/caveman); output-only effect on bill ~1–3% — [Implicator.ai](https://www.implicator.ai/caveman-claude-code-skill-cuts-output-20-your-bill-barely-notices-2/)
- context-mode: median −99.4% bytes on large-output rows (self-run) — [context-mode README](https://github.com/mksglu/context-mode)
- token-optimizer: ~8% of spent+saved over 1,644 sessions (author's own) — [token-optimizer README](https://github.com/alexgreensh/token-optimizer)
- One comparison: token-optimizer ~18% and a code-review-graph tool ~5% against a 284,473-token baseline; a single lean CLAUDE.md reported 40% — author-run, not independent — [computingforgeeks](https://computingforgeeks.com/reduce-claude-code-token-usage-tools/) (via search summary; page not read in full)
- Ponytail (less generated code): −22% tokens, −20% cost in one FastAPI+React test — [Pillitteri](https://pasqualepillitteri.it/en/news/7881/caveman-rtk-pxpipe-headroom-claude-code-tokens)
- golden-thread handoffs: 20–66% lower cost over 8 runs (no methodology published) — [golden-thread](https://github.com/shaven/golden-thread)

### Inferences
- Most reliable first step is measurement (`/usage` attribution + `ccusage`) to see whether waste is in context size, cache misses, subagents or tool output before installing anything.
- Ranked for this pipeline (zero cost, commercial-OK licenses): 1) built-in `/usage` + ccusage; 2) lean CLAUDE.md / move detail into skills; 3) project-specific PreToolUse hook or quiet/`--oneline` CLI output modes; 4) RTK (Apache core) for generic git/ls/grep output; 5) context-mode (ELv2 — free to use commercially, not resell) if large logs/web fetches dominate. Avoid token-optimizer (noncommercial license unless qualifying as tiny business), pxpipe (exact-value hallucination), and heavy frameworks.

### Gaps
- No independent, multi-run, peer-reviewed benchmark of any of these tools on Claude Code was found; all numbers are self-reported or single-user anecdotes.
