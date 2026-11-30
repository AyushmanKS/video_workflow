# Official Anthropic guidance on minimizing token and context usage in Claude Code (as of Nov 2026)

Scope note: all sources below are official Anthropic pages (code.claude.com docs, platform.claude.com docs, claude.dev/anthropic.com engineering posts), fetched 2026-11-30. The docs track Claude Code v2.1.3xx and the Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2 model generation. Many behaviours carry "requires v2.1.NNN or later" notes; check `claude --version` before relying on a feature. Third-party write-ups were consulted only to locate topics and are flagged where mentioned.

## 1. /clear, /compact (manual and auto), tool-result clearing, memory files; fresh session vs compact

### Takeaway
Anthropic's guidance is explicit: `/clear` between unrelated tasks costs nothing and is preferred whenever you don't need continuity; `/compact` is itself a large request (it reads the whole conversation) and should be run deliberately at natural breaks, with a focus instruction. On 1M-window models the default auto-compact point is about 967K tokens, which matches the measured ~966k peak, so by default Claude Code lets a session grow almost to 1M before doing anything. The auto-compact window can be lowered (minimum 100K) with `/autocompact`, `autoCompactWindow`, `--autocompact`, or `CLAUDE_CODE_AUTO_COMPACT_WINDOW`.

### Cited Findings
**Why long sessions are expensive**
- "Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results. With prompt caching, Claude Code re-reads that history at the cached token rate, so a one-line question in a session that has been open all day still draws usage for the whole conversation." — [Manage costs](https://code.claude.com/docs/en/costs)
- "With a 1M-token window on most current models and compaction near the top of it, you'll rarely run out of context. You can still *pay* for context you don't need… a session that's collected three unrelated tasks re-reads all three on every turn of the fourth. That's discounted while the cache is warm and full price once it expires." — [Best practices: Keep cost and context down](https://code.claude.com/docs/en/best-practices)
- Unexpectedly high spend "usually traces back to long sessions that were never cleared or to Opus left as the default model. The highest-impact habits… are clearing between unrelated tasks and matching the model to the job." — [Manage costs](https://code.claude.com/docs/en/costs)

**/clear**
- "`/clear` between unrelated tasks. It costs nothing, and it means the next task doesn't keep paying for the previous one's history. `/clear oauth-migration` names the session you're leaving, so you can come back to it later." — [Best practices](https://code.claude.com/docs/en/best-practices)
- "When you want a fresh start instead of continuity, `/clear` costs nothing." — [Manage costs: Why usage climbs in a long session](https://code.claude.com/docs/en/costs)
- Two-corrections rule: "after two failed corrections run `/clear` and write a better prompt instead of a third… a third correction mostly adds to a conversation that already contains two failed attempts for Claude to keep re-reading." — [Best practices](https://code.claude.com/docs/en/best-practices)
- `/usage` session totals reset on `/clear` (since v2.1.211). — [Manage costs](https://code.claude.com/docs/en/costs)

**/compact and auto-compaction**
- "On a long session `/compact` is itself a big request, since it reads the whole conversation to summarize it, and even more so once the cache has expired." — [Best practices](https://code.claude.com/docs/en/best-practices)
- Compaction sends a separate summarization request that repeats the system prompt, tools and history; "While the cache is warm, that request reads your prefix from the cache. A mid-session `/compact` then costs a fraction of what the context size suggests… After a break longer than the cache lifetime, there is no cache left to read, so the summarization request reprocesses that history as uncached input. This is why `/compact` costs the most when you resume an old session." — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- "To choose when its overhead happens, run `/compact` at a natural break in your work, such as between tasks, instead of waiting for auto-compaction to trigger mid-task. If you've gone down a path you want to abandon entirely, `/rewind` to an earlier turn instead. Rewinding truncates back to a prefix that is already cached." — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Focused compaction: `/compact Focus on code samples and API usage`; or a "# Compact instructions" section in CLAUDE.md. — [Manage costs](https://code.claude.com/docs/en/costs)
- Partial compaction: `/rewind` → "Summarize from here" / "Summarize up to here". — [Context window](https://code.claude.com/docs/en/context-window)
- Default thresholds: "Models running with a native 1M window compact before the window fills, at about 967K tokens by default. These include the Fable models, Sonnet 5 and later, Haiku 5.5, and Opus 4.7 and later." — [Model configuration: Default auto-compact thresholds](https://code.claude.com/docs/en/model-config)
- Ways to lower it: `/autocompact 500k` (saved per model under `modelSettings`), `"autoCompactWindow": 200000` in settings, `--autocompact` flag for one launch, `CLAUDE_CODE_AUTO_COMPACT_WINDOW=200000` (takes precedence; v2.1.304+ accepts `200k`). Minimum 100K; capped at the model's window. — [Model configuration: Set the auto-compact window](https://code.claude.com/docs/en/model-config)
- `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` makes 1M-native models behave as 200K and compact at the 200K boundary. — [Model configuration: Turn off 1M context](https://code.claude.com/docs/en/model-config)
- `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE` sets a percentage (1–100) of the auto-compact window at which compaction triggers; it can only lower, not raise, the threshold. `DISABLE_AUTO_COMPACT=1` turns off auto and idle compaction (manual `/compact` still works); `DISABLE_COMPACT=1` disables all compaction. — [Environment variables](https://code.claude.com/docs/en/env-vars)
- Idle compaction: "On the one-hour cache, a session past about 200K tokens that sits idle is compacted shortly before the cache expires, so after lunch you continue from a summary. If you don't need the history at all, a fresh session still costs less." — [Best practices](https://code.claude.com/docs/en/best-practices). Threshold env var `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` defaults to 200000 (minimum 100000); disable with setting `idleCompaction: false` (v2.1.290+). — [Environment variables](https://code.claude.com/docs/en/env-vars); [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)

**What survives compaction**
- Re-injected from disk: system prompt, output style, project-root CLAUDE.md, unscoped rules, auto memory, skill descriptions, plan-mode plan, fresh git status. Path-scoped rules and nested CLAUDE.md reload on demand. Up to five most recently modified files read/edited are re-read (a file over 5,000 tokens comes back only as a path reference). Invoked skill bodies are re-injected "capped at 5,000 tokens per skill and 25,000 tokens total; oldest dropped first." Background commands and background subagents keep running. SessionStart hooks with the `compact` matcher run and add their output. — [Context window: What survives compaction](https://code.claude.com/docs/en/context-window)
- Illustrative session: 22,225 tokens before `/compact`, 17,095 after (startup content + 1,725-token summary + re-read files + skill body). — [Context window](https://code.claude.com/docs/en/context-window)

**Tool-result clearing**
- Claude Code itself clears old tool results: `/usage`'s cache line counts "expected rebuild (compaction or tool-result clearing)" — "when Claude Code has itself just rewritten the conversation, by compaction or by clearing old tool results from context, it counts the same kind of miss as an expected rebuild." — [Manage costs: Prompt cache statistics](https://code.claude.com/docs/en/costs)
- Anthropic's engineering guidance: clearing tool results is "the lightest form of compaction" and "one of the safest" ways to reduce context once a result has been used. — [Effective context engineering for AI agents (Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- API-level equivalent (for Agent SDK / direct API builds): context editing strategy `clear_tool_uses_20250919` clears tool results beyond a configured threshold; it invalidates cached prefixes when content is cleared. — [Context editing (API docs)](https://platform.claude.com/docs/en/build-with-claude/context-editing)

**Memory files**
- CLAUDE.md files above the working directory load at launch; subdirectory CLAUDE.md files load on demand. Auto memory loads "up to the first 200 lines or 25KB of `MEMORY.md`"; topic files are read on demand. — [Memory](https://code.claude.com/docs/en/memory)
- Editing project-root CLAUDE.md mid-session does not break the cache and does not take effect until `/clear`, `/compact`, or restart. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Use `/rename` before `/clear`, then `/resume` (or `claude --resume <name>`) to return to a session. — [Manage costs](https://code.claude.com/docs/en/costs); [Best practices](https://code.claude.com/docs/en/best-practices)
- `/btw` answers a side question "without adding anything to the history". — [Best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- The measured 430–530k average / ~966k peak is the documented default behaviour for 1M-native models (auto-compact ≈967K). Setting `autoCompactWindow` (e.g. 200000) or `CLAUDE_CODE_DISABLE_1M_CONTEXT=1` caps the per-request context, and therefore the cache-read volume per request, at roughly a fifth of the current average.
- For a staged pipeline, the documented pattern is: one stage per session (or `/clear` between stages), with stage state written to files (the pipeline's own `status`/manifest) rather than carried in conversation history. Compaction is the fallback, not the strategy.
- Prefer `/rewind` over `/compact` to drop a failed branch, because rewind hits an existing cache entry.

### Gaps
- No official user-facing setting to tune Claude Code's built-in tool-result clearing (thresholds, how many recent results are kept) was found. Third-party write-ups describe it ("microcompact"), but those are not authoritative and are omitted here.
- The full `idleCompaction` and `autoCompactEnabled` settings entries could not be read (page truncated); defaults are inferred from the env-var and best-practices pages.

## 2. Prompt caching in Claude Code: TTL, pricing, usage limits, invalidation

### Takeaway
On a Claude subscription within plan usage, Claude Code uses a 1-hour TTL for the main conversation and 5 minutes for subagents and helpers. On API keys, usage credits, or cloud providers, everything defaults to 5 minutes. Cache reads cost 0.05× base input on Opus 5.5 and Sonnet 5.5 (0.1× on most other models), writes cost 1.25× (5m) or 2× (1h). Cache reads are cheap per token but still count toward usage, and at 5.6B cache-read tokens they dominate the bill. Anything that changes the prefix forces a full uncached rebuild: model switch, effort change on older models, fast-mode toggle, MCP or tool-set changes, plugin MCP changes, deny rules when tool search is off, compaction, image eviction, and upgrades.

### Cited Findings
**TTL rules**
- Two buckets. **Main conversation:** interactive turns, `-p` runs, and Agent SDK turns. **Everything else:** subagents, workflows, teammates, forks, compaction, and titles. Defaults: "Claude subscription, within plan usage: Main conversation One hour; Everything else Five minutes (except server-controlled helper requests, one hour). Usage credits, API key, or cloud provider: Five minutes" for both. — [Prompt caching in Claude Code: Which TTL each request gets](https://code.claude.com/docs/en/prompt-caching)
- When a subscription goes over its limit and draws on usage credits, Claude Code drops the main conversation to 5m. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Controls (`5m` or `1h`, v2.1.242+): `promptCacheTtl` setting or `CLAUDE_CODE_PROMPT_CACHE_TTL` for the main conversation; `subagentPromptCacheTtl` or `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` for everything else; per-subagent `experimental.cacheTtl` frontmatter (v2.1.248+); `ENABLE_PROMPT_CACHING_1H=1`; `FORCE_PROMPT_CACHING_5M=1` overrides everything. To verify, run `claude -p "hello" --output-format json` and check `usage.cache_creation.ephemeral_1h_input_tokens` vs `ephemeral_5m_input_tokens`. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- The TTL is measured from the start of the request, not the end of the response: "A 4-minute streamed response leaves about 1 minute for a follow-up request to reuse the prefix." Each hit resets the lifetime at no cost. — [Prompt caching (API)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- "The longer TTL helps when you leave a session idle and come back… It costs more on short bursts of work that never idle past five minutes." — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)

**Pricing (per MTok, Anthropic API list)**
| Model | Base input | 5m write | 1h write | Cache read | Output |
|---|---|---|---|---|---|
| Opus 5.5 | $4 | $5 | $8 | $0.20 (0.05×) | $20 |
| Sonnet 5.5 | $2 | $2.50 | $4 | $0.10 (0.05×) | $10 |
| Haiku 5.5 (≤100K prompt) | $0.10 | $0.125 | $0.20 | $0.01 | $0.50 |
| Haiku 5.5 (>100K prompt) | $0.50 | $0.625 | $1 | $0.05 | $2.50 |
| Fable 5.2 | $8 | $10 | $16 | $0.20 (0.025×) | $40 |
— [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Break-even: 5m caching pays off after one read; 1h after two reads. — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 1M context is standard-priced on 4.6+ models (except Haiku 5.5): "A 900k-token request is billed at the same per-token rate as a 9k-token request." For Haiku 5.5, prompt length includes cache reads and writes, so a request over 100K pays the higher rates even if most of it is a cache hit. — [Pricing: Long context pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude 4.7+ tokenizer "produces approximately 30% more tokens for the same text." — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Minimum cacheable prefix is 512 tokens on Opus 5.5, Sonnet 5.5, and Haiku 5.5. — [Prompt caching (API)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

**Subscription and usage limits**
- Pro/Max/Ultra usage is included in the plan; `/usage` shows plan usage bars, attribution by skill, subagent, plugin and MCP server, and recommendations for any behaviour that accounts for ≥10% of recent usage (e.g. long context, cache misses). Press `f` to apply fixable rows (v2.1.305+). — [Manage costs: Plan usage breakdown](https://code.claude.com/docs/en/costs)
- Cached history is re-read "at the cached token rate" and "still draws usage for the whole conversation". — [Manage costs](https://code.claude.com/docs/en/costs)
- API rate limits: "Cache hits are not deducted against your rate limit." — [Prompt caching (API)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- Anthropic built Claude Code around the cache hit rate: the team "alerts on the cache hit rate and declares SEVs when it drops too low", because a high hit rate "allows more generous subscription rate limits". — [Lessons from building Claude Code: Prompt caching is everything (Apr 30, 2026)](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)

**What invalidates the cache in Claude Code**
- Layer order: system prompt plus tool definitions, then project context (CLAUDE.md, auto memory, unscoped rules), then the conversation. A change to an earlier layer recomputes everything after it. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- **Invalidating:** switching models (`opusplan` plan-mode toggles count, as do skill/command `model:` overrides and automatic model fallback); changing effort (except on Opus 5.5, Sonnet 5.5, Haiku 5.5, and Fable 5.1+ with an API key or subscription); fast-mode toggle; connecting or removing MCP servers when tool search is off; plugin MCP changes; bare-tool deny rules when tool search is off; compaction; accumulating images past the request limits (oldest removed in batches); upgrading Claude Code (first turn after restart). — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- **Cache-safe:** editing repo files; editing CLAUDE.md mid-session; changing permission mode; changing output style; invoking skills and commands (appended as messages); `/recap`; `/rewind`; spawning a subagent (the parent's prefix is untouched). — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Cache scope is effectively one machine plus directory. Parallel sessions in the same directory share a prefix. Sequential sessions share it only if the startup git-status snapshot matches. — [Prompt caching in Claude Code: Cache scope](https://code.claude.com/docs/en/prompt-caching)
- Other periodic full-context senders: session-scoped scheduled tasks and `/loop`, cross-session messages (set `crossSessionInbound: hold`), goal check-ins (≤3 per goal; `CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0` turns them off), prompt suggestions (mostly cache reads), session recap, idle compaction. — [Manage costs: Background token usage / Why usage climbs](https://code.claude.com/docs/en/costs)
- `/loop`: "Each run is another turn in the same session, so don't leave one going in a long conversation." — [Best practices](https://code.claude.com/docs/en/best-practices)
- Diagnostics: `/usage` shows a `Prompt cache (main)` line with hit %, misses, likely cause (v2.1.260+) and warm/cold state with TTL (v2.1.251+). The statusline `current_usage` exposes `cache_creation_input_tokens` and `cache_read_input_tokens`. — [Manage costs](https://code.claude.com/docs/en/costs); [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- "Pick your model and effort level at the top of a session, then save `/compact` for natural breaks between tasks." — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)

### Inferences
- With 5.6B cache-read tokens against 24M output, the lever is the size of the context re-read per request multiplied by the number of requests. Caching already discounts each read 20× on Opus 5.5. Further savings must come from smaller contexts (clear, a lower auto-compact window, stage-scoped sessions) and fewer requests carrying big contexts (move tool-heavy loops into subagents or `-p` runs).
- At Opus 5.5 list prices, 5.6B cache reads ≈ $1,120 and 24M output ≈ $480 (arithmetic from the [pricing page](https://platform.claude.com/docs/en/about-claude/pricing)). On a subscription these are not billed in dollars but consume plan limits proportionally.
- Progress-update loops during long renders (e.g. every 3–5 min) re-send the full main context each time. A small context, or posting progress from a background Monitor or script, minimizes this.

### Gaps
- Anthropic does not publish the exact weighting of cache-read tokens against Pro/Max/Ultra plan limits. Only the qualitative statements above are documented.

## 3. Subagents: isolation, returns, per-agent models, when they save vs waste

### Takeaway
Subagents keep verbose work out of the main context: only the final report plus a small metadata trailer comes back. They are not free, though. Each subagent sends its own requests against the same usage, cold-starts its own cache with a 5m TTL by default even on a subscription, and re-gathers context. They save tokens when the delegated work is high-volume and the summary is short, and when they run on a cheaper model (`model: haiku` or `sonnet`). They waste tokens for back-and-forth work or phases that share a lot of context.

### Cited Findings
- Isolation: each subagent has "its own context window"; non-fork subagents start fresh, without the parent's history, skills, or files. Initial context is their system prompt, the task message, CLAUDE.md, git status, preloaded skills and a sibling roster. Explore and Plan skip CLAUDE.md and git status "to keep research fast and inexpensive"; `omitClaudeMd: true` does the same for custom agents. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- What returns: "Only the summary and a small metadata trailer come back" (example: subagent used 9,890 tokens in its own window, returned a 420-token summary). — [Context window](https://code.claude.com/docs/en/context-window)
- "Running many subagents that each return detailed results can consume significant context, and each subagent spends tokens of its own while it runs." — [Subagents](https://code.claude.com/docs/en/sub-agents)
- Costs: "What they cost you is mostly tokens, since every subagent sends its own requests and they count against the same usage as your main conversation… a fresh subagent first has to gather context your conversation already had, so it can end up *slower*." Also: "by default it's the same model (or a smaller one) on the same task. You get parallelism or a fresh pair of eyes out of it, but not a smarter answer." — [Best practices: Know what subagents cost](https://code.claude.com/docs/en/best-practices)
- Pay-offs: parallel independent work; "Keeping long output, like a full test run or a wide search, out of your main conversation, where it would otherwise ride along for the rest of the session"; an unbiased reviewer; a reduced toolset. — [Best practices](https://code.claude.com/docs/en/best-practices)
- Advice: set `model: haiku` for simple work; "Ask for short summaries back, so twenty results don't fill your context anyway"; check `/usage` for each subagent type's share. — [Best practices](https://code.claude.com/docs/en/best-practices). The engineering blog cites condensed sub-agent summaries of roughly 1,000–2,000 tokens. — [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- When not to use one: frequent back-and-forth, phases sharing significant context, quick targeted changes, latency-sensitive work. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- Model selection: frontmatter `model: sonnet|opus|haiku|fable|<id>|inherit`. Precedence: per-invocation param > frontmatter > `CLAUDE_CODE_SUBAGENT_MODEL` > parent model. `CLAUDE_CODE_SUBAGENT_MODEL` + `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (v2.1.257+) forces one model on all subagents. Frontmatter `effort`, plus a `CLAUDE_CODE_SUBAGENT_EFFORT` fallback. — [Subagents](https://code.claude.com/docs/en/sub-agents); [Model configuration](https://code.claude.com/docs/en/model-config)
- "A switch to Opus also applies to the subagents that inherit your session's model. For simple subagent tasks, specify `model: haiku`." — [Manage costs](https://code.claude.com/docs/en/costs)
- Built-ins: Explore runs on Opus with a subscription (override with your own `Explore` agent using `model: haiku`). Plan inherits the parent model. claude-code-guide and web-fetch use Haiku. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- Model switching should happen via a subagent, not mid-session: "at 100k tokens into an Opus conversation, answering a simple question with Haiku can cost more than letting Opus answer, because Haiku must rebuild the cache." — [Prompt caching is everything](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)
- Cache: a subagent's first request doesn't read the parent's cache, and it gets 5 minutes even on a subscription unless you set `subagentPromptCacheTtl`. A **fork** inherits the parent's prompt, tools and history exactly, so its first request reads the parent cache, but it carries the full parent context. Resumed subagents (`SendMessage`) keep full history and can read their earlier cache. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching); [Subagents](https://code.claude.com/docs/en/sub-agents)
- Context levers in agent definitions: `tools`/`disallowedTools`; inline `mcpServers` keeps MCP tool descriptions out of the main context; `skills` preloads full skill content (cost); a startup warning appears when combined agent descriptions exceed 15,000 tokens; per-subagent `autoCompactWindow` ≥100000 (v2.1.296+). Defaults: 20 concurrent subagents (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`), nesting depth 3. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- In `claude -p` and the Agent SDK, custom subagents start in the background by default. Interactive sessions use fork mode by default (`CLAUDE_CODE_FORK_SUBAGENT=0` lets Claude wait for subagents instead). — [Subagents](https://code.claude.com/docs/en/sub-agents)
- Agent teams: "approximately 7x more tokens than standard sessions when teammates run in plan mode." Use Sonnet for teammates and keep teams small. — [Manage costs](https://code.claude.com/docs/en/costs)

### Inferences
- For this pipeline, read-heavy and verbose stages (research, QA log parsing, analytics digestion, reviewer passes) fit non-fork subagents with `model: sonnet` or `haiku`, a narrow `tools` list, `omitClaudeMd: true` where project rules aren't needed, and an explicit short-report contract. Forks are the wrong tool for token reduction because they carry the full parent context.
- Defining an `Explore` override with `model: haiku` stops automatic broad searches from running on Opus.

### Gaps
- No official per-stage break-even numbers exist for subagent vs inline work. The guidance is qualitative.

## 4. Skills (progressive disclosure) vs CLAUDE.md size; imports

### Takeaway
CLAUDE.md, its @imports, unscoped rules, and the first 200 lines / 25KB of MEMORY.md load every session and sit in every request. Skills cost only their description (truncated at 1,536 chars) until invoked, and their supporting files and scripts load only on demand. Target CLAUDE.md under 200 lines. Imports do not reduce cost. Path-scoped rules and nested CLAUDE.md files do.

### Cited Findings
- "Aim to keep CLAUDE.md under 200 lines by including only essentials." Move workflow-specific instructions to skills, which "load on-demand only when invoked". — [Manage costs](https://code.claude.com/docs/en/costs)
- "Size: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence… Imports help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them." Imports recurse up to four hops. Files over 4 MiB are skipped. A startup warning appears when per-file length, or the combined total, is exceeded. — [Memory](https://code.claude.com/docs/en/memory)
- Block-level HTML comments (`<!-- … -->`) in CLAUDE.md "are stripped before the content is injected into Claude's context". — [Memory](https://code.claude.com/docs/en/memory)
- Path-scoped rules (`.claude/rules/` with `paths:` frontmatter) and nested CLAUDE.md load only when matching files are touched. They are summarized away at compaction and reload on demand. — [Memory](https://code.claude.com/docs/en/memory); [Context window](https://code.claude.com/docs/en/context-window)
- `/doctor` proposes trims (it cuts what Claude can derive from the code, such as layouts, dependency lists and architecture overviews). `/doctor prompt-audit` (v2.1.283+) audits CLAUDE.md, rules, skills, agents and output styles. `/context` and `/context all` show what loaded. — [Memory](https://code.claude.com/docs/en/memory); [Best practices](https://code.claude.com/docs/en/best-practices)
- "Only write down what Claude can't find by reading the repo, or what it would otherwise spend time rediscovering every session." — [Best practices](https://code.claude.com/docs/en/best-practices)
- Skills: description plus `when_to_use` is "truncated at 1,536 characters" in the listing. Every listed skill adds to context every turn. "A skill's body loads only when it's used." The body enters as one message and stays across later turns (an identical re-invoke adds only an "already loaded" note). "Keep `SKILL.md` under 500 lines." Supporting files load when needed. Scripts are "executed, not loaded". `disable-model-invocation: true` removes the description from context (the skill runs only when the user invokes it). `context: fork` runs the skill in a subagent so only its result returns. `/skill-doctor` reports each skill's context cost. — [Skills](https://code.claude.com/docs/en/skills)
- After compaction, skill bodies are re-attached keeping the first 5,000 tokens each, within a 25,000 total, so the most important instructions belong at the top. — [Skills](https://code.claude.com/docs/en/skills); [Context window](https://code.claude.com/docs/en/context-window)
- Illustrative startup budget: system prompt 4,200; MEMORY.md 680; env 280; MCP names 120; skill descriptions 450; user CLAUDE.md 320; project CLAUDE.md 1,800 tokens. — [Context window](https://code.claude.com/docs/en/context-window)
- Rules that must be enforced every time belong in hooks or deny rules, not CLAUDE.md. — [Best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- Long procedural content in CLAUDE.md (gates, language policy, puppet rules) could move to skills or path-scoped rules. Only identity, non-negotiables and pointers would remain.
- `disable-model-invocation: true` suits rarely used, user-triggered skills (e.g. `/publish`, `/performance`). It removes their description cost from every request.
- Many synced or vendored skills (e.g. the yt-* and seo-* families) each add their description to every turn. Disabling unused ones via `skillOverrides` reduces the base prefix. The `skillOverrides` setting is named in [Memory](https://code.claude.com/docs/en/memory), but its full semantics were not fetched.

### Gaps
- No total skill-listing budget (tokens or % of context) was found in the fetched portion of the Skills page.

## 5. Hooks to trim tool output; Bash/Read/MCP output limits; max output tokens

### Takeaway
Hooks can shrink what enters context. PreToolUse `updatedInput` can rewrite a command (e.g. append `| tail -n 100`), and PostToolUse `updatedToolOutput` replaces the output Claude sees for built-in and MCP tools. Built-in caps: Bash output ~30,000 chars inline (configurable up to 150,000, overflow spilled to a file with a 2,000-char preview), Read 25,000 tokens per call, MCP 25,000 tokens (warning at 10,000), hook-injected text 10,000 chars.

### Cited Findings
- Official example: "Instead of Claude reading a 10,000-line log file to find errors, a hook can grep for `ERROR` and return only matching lines, reducing context from tens of thousands of tokens to hundreds." The doc gives a PreToolUse hook that rewrites test commands to `… 2>&1 | tail -n 100` via `updatedInput`. — [Manage costs: Offload processing to hooks and skills](https://code.claude.com/docs/en/costs)
- PostToolUse `updatedToolOutput` "Replaces the tool's output with the provided value before it is sent to Claude. The value must match the tool's output shape." For built-ins, a mismatched shape is ignored. The Bash shape is `{stdout, stderr, interrupted, isImage}`. `updatedMCPToolOutput` is the older MCP-only field. Warning: "Stripping error details that Claude needs can cause it to proceed on a false assumption." — [Hooks reference](https://code.claude.com/docs/en/hooks)
- PreToolUse `updatedInput` "Replaces the entire input object, so include unchanged fields alongside modified ones". Permission rules are checked against the returned input. — [Hooks reference](https://code.claude.com/docs/en/hooks)
- Hook `additionalContext`, `systemMessage`, and stdout are capped at 10,000 characters each. Over the cap, output is saved to a file and replaced by its path plus a 2,000-char preview. The cap has no override. — [Hooks reference](https://code.claude.com/docs/en/hooks)
- PreCompact stdout "becomes instructions for the compaction summary". SessionStart with the `compact` matcher re-injects context after compaction. — [Hooks reference](https://code.claude.com/docs/en/hooks); [Context window](https://code.claude.com/docs/en/context-window)
- Bash: output inline "up to roughly 30,000 characters by default; past that, the path of a file saved to the session directory… plus a preview of up to the first 2,000 characters". `BASH_MAX_OUTPUT_LENGTH` defaults to 30000 with a 150000 ceiling. The `bashOutputMaxChars` setting takes precedence. — [Tools reference](https://code.claude.com/docs/en/tools-reference); [Environment variables](https://code.claude.com/docs/en/env-vars)
- Read: at most 25,000 tokens per call (`CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS`). Refuses whole files over 256 KB, so larger files are read in pages with `offset`/`limit`. — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- MCP: `MAX_MCP_OUTPUT_TOKENS` defaults to 25000, with a warning above 10,000. Text results over 50,000 chars are saved to a file. `CLAUDE_CODE_MAX_MCP_DESCRIPTION_LENGTH` defaults to 4096 chars (16384 via tool search). — [Environment variables](https://code.claude.com/docs/en/env-vars)
- `CLAUDE_CODE_MAX_OUTPUT_TOKENS` sets max output per request (defaults vary by model; 32000 for unresolved IDs, cap 128000). — [Environment variables](https://code.claude.com/docs/en/env-vars)
- WebFetch content sizes (API tool): average page ~2,500 tokens; large doc page ~25,000; 500 kB PDF ~125,000. — [Pricing: Web fetch tool](https://platform.claude.com/docs/en/about-claude/pricing)
- "Write specific prompts: Vague requests… trigger broad scanning." — [Manage costs](https://code.claude.com/docs/en/costs)

### Inferences
- Pipeline CLI commands (`pipeline status`, `qa`, `progress`, render logs) should emit compact, summary-first output by design (e.g. a `--oneline`/`--json --brief` mode). This avoids repeated 30k-char Bash results that ride along in context. A PreToolUse/PostToolUse hook can enforce truncation for known noisy commands (ffmpeg, model loaders).
- Lowering `BASH_MAX_OUTPUT_LENGTH` (e.g. to 10000) is an official knob that caps per-call context growth. Overflow still lands in a file Claude can grep.

### Gaps
- No `Read`-tool `updatedToolOutput` shape example is documented.

## 6. Images and screenshots: token cost and downscaling

### Takeaway
An image costs ⌈w/28⌉×⌈h/28⌉ visual tokens. On Claude 4.7+ (high-res tier), the cap is 2,576 px long edge / 4,784 tokens; on the standard tier it is 1,568 px / 1,568 tokens. Images stay in context for every later request until evicted, and eviction itself breaks the cache. Anthropic recommends downsampling when high fidelity isn't needed.

### Cited Findings
- Formula and tiers: "An image… costs `⌈width / 28⌉ × ⌈height / 28⌉` visual tokens." High-resolution tier (Claude 4.7 and later): max long edge 2,576 px, max 4,784 visual tokens. Standard tier: 1,568 px, 1,568 tokens. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Examples (high-res tier): 200×200 = 64 tokens; 1000×1000 = 1,296; 1920×1080 = 2,691 (not resized); 2000×1500 = 3,888; 3840×2160 → 2576×1449 = 4,784. — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- "High-resolution images can use up to roughly three times more visual tokens… If you don't need the additional fidelity… downsample images before sending to control token costs… prefer resizing images before uploading them." — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- Limits: 600 images per API request for non-200k models (100 for 200k-context models); max 8000×8000 px; stricter per-image dimension limit when a request has >20 images (including images from earlier turns). — [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- In Claude Code, when image/PDF count or total size limits are reached, "Claude Code removes a batch of the oldest images and PDFs… Removing images changes the messages that held them, so the next request reprocesses the conversation from the earliest of those messages onward." Adding or removing images anywhere invalidates the system and messages cache levels at the API level. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching); [Prompt caching (API)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

### Inferences
- For visual QA of 1080×1920 frames, a frame costs ~2,691 tokens on Opus 5.5 and is re-read on every later turn. Downscaling to ~540×960 (about 20×35 = 700 tokens), contact sheets/tiles, and doing image review inside a subagent (so images never enter the main context) are the token-efficient patterns.

### Gaps
- No Claude Code setting for automatic image downscaling was found in the fetched pages.

## 7. Headless mode, Agent SDK, background tasks, Monitor: long-running jobs without polling

### Takeaway
Officially recommended for automation: `claude -p` (ideally `--bare`, which skips CLAUDE.md, auto memory, skills, plugins, MCP and hooks discovery) with `--max-turns`/`--max-budget-usd`, JSON output that reports cost, and session resume by ID. Long jobs should be run in the background (`run_in_background`) or watched with the Monitor tool, which pushes each output line as an event. This replaces repeated polling turns that re-send the whole context.

### Cited Findings
- `--bare` "reduce[s] startup time by skipping auto-discovery of your hooks, skills, custom commands, subagents, installed plugins, MCP servers, auto memory, and CLAUDE.md"; context is supplied explicitly via `--append-system-prompt[-file]`, `--settings`, `--mcp-config`, `--agents`, `--plugin-dir`. "`--bare` is the recommended mode for scripted and SDK calls that don't need hooks, and will become the default for `-p` in a future release." It requires `ANTHROPIC_API_KEY` (no subscription OAuth), skips system reminders, and disables background tasks. — [Headless / programmatic](https://code.claude.com/docs/en/headless)
- `--output-format json` includes `total_cost_usd` and a per-model breakdown. `--json-schema` returns `structured_output`. `--continue`/`--resume <id>` continue sessions. — [Headless](https://code.claude.com/docs/en/headless)
- Spend limits: `--max-turns` or `--max-budget-usd` with `-p`. — [Best practices](https://code.claude.com/docs/en/best-practices)
- Background commands: `run_in_background: true`. In unattended sessions they are limited to 30 min by default, up to 2 h max. Foreground commands that hit their timeout move to the background (unless they start with `sleep`). The background task's output file is read with `Read` (TaskOutput removed in v2.1.277). — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- Monitor tool: "Runs a command in the background and feeds each output line back to Claude, so it can react to log entries, file changes, or polled status mid-conversation." It can also open a WebSocket. — [Tools reference](https://code.claude.com/docs/en/tools-reference)
- `-p` runs wait for background work at exit. The default idle cap is 10 min (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`). Monitor watches time out 5 min after start by default. — [Headless](https://code.claude.com/docs/en/headless)
- Cost of idle-time turns: scheduled tasks, cross-session messages and goal check-ins each send the full context. — [Manage costs](https://code.claude.com/docs/en/costs)
- For laptop-closed recurring work, `/schedule` creates cloud scheduled tasks (requires a claude.ai login). — [Best practices](https://code.claude.com/docs/en/best-practices)
- For Agent SDK fleets, there is guidance to "improve prompt caching across users and machines" by moving the auto-memory location out of the system prompt. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching) (links to agent-sdk/modifying-system-prompts; not fetched)

### Inferences
- Splitting the pipeline into one `claude -p` (or `/clear`-separated) invocation per stage bounds each stage's context to that stage's needs. The orchestrator state lives in `pipeline status` and manifests, not chat history.
- `--bare` requires an API key, which is a paid credential. Under the zero-cost constraint (subscription), use plain `-p` with a trimmed CLAUDE.md, `--setting-sources`, `--strict-mcp-config`/`--mcp-config`, `--tools` restrictions, and `omitClaudeMd` agents instead. Verify these flags in the CLI reference (not fetched).
- Progress reporting every 3–5 min from the main session adds a full-context request each time. A background script that writes progress, read only when asked, or Monitor events with terse lines, is cheaper.

### Gaps
- The CLI reference page (exact flags such as `--strict-mcp-config`, `--setting-sources`, `--tools`) was not fetched in this pass.

## 8. Plan mode, model selection (/model, opusplan), effort/thinking

### Takeaway
Pick the model and effort at session start and don't change them mid-session (a change forces a full cache rebuild, except effort on the 5.5 generation). Sonnet 5.5 costs half of Opus 5.5 per token. Haiku 5.5 is ~40× cheaper but has a price step above 100K-token prompts. The 5.5 models default to `medium` effort and always think; thinking tokens bill as output. `opusplan` toggles models on each plan-mode entry and exit and so breaks the cache each time. Plan mode itself is cache-safe.

### Cited Findings
- "Sonnet handles most coding tasks well and costs less than Opus. Reserve Opus for complex architectural decisions or multi-step reasoning." — [Manage costs](https://code.claude.com/docs/en/costs). "The default Opus 5.5 handles most coding well and Sonnet costs less on routine work… Haiku is a good fit for subagents doing simple jobs." — [Best practices](https://code.claude.com/docs/en/best-practices)
- Effort: Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 default to `medium`. Use `/effort low` for quick reviewed exchanges and `high`/`xhigh` for tricky correctness. "Save `max` for a hard problem… On ordinary tasks it tends to overthink." `ultrathink` gives a one-off deep turn. — [Best practices](https://code.claude.com/docs/en/best-practices); [Model configuration](https://code.claude.com/docs/en/model-config)
- "Thinking tokens are billed as output tokens, and the default budget can be tens of thousands of tokens per request." Thinking can't be turned off on Opus 5.5, Sonnet 5.5, Haiku 5.5, or Fable; `MAX_THINKING_TOKENS` applies only to fixed-budget models (Opus 4.6 and Sonnet 4.6 with adaptive thinking disabled). — [Manage costs](https://code.claude.com/docs/en/costs); [Model configuration](https://code.claude.com/docs/en/model-config). *Outdated-advice flag: older guides recommending `MAX_THINKING_TOKENS=8000` do not apply to the current 5.5 models.*
- Effort precedence: `CLAUDE_CODE_EFFORT_LEVEL` > in-session `/effort` > `--effort` > settings (`modelSettings`, `effortLevel`) > model default. — [Model configuration](https://code.claude.com/docs/en/model-config)
- `opusplan`: Opus in plan mode, Sonnet in execution, "so each plan-mode toggle is a model switch and starts a fresh cache." Plan mode itself is implemented as tools (`EnterPlanMode`/`ExitPlanMode`) and messages, so it is cache-safe. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching); [Prompt caching is everything](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)
- Plan mode is recommended for complex tasks "preventing expensive re-work"; press Esc early and `/rewind` to course-correct. — [Manage costs](https://code.claude.com/docs/en/costs)
- Effort changes keep the cache on Opus 5.5, Sonnet 5.5, Haiku 5.5, and Fable 5.1+ (API key or subscription); on other models they invalidate it. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Haiku 5.5 runs with a 1M window and auto-compacts at ~967K by default, but costs more per token above 100K prompt tokens (prompt length includes cache reads). — [Model configuration](https://code.claude.com/docs/en/model-config); [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

### Inferences
- If Haiku 5.5 subagents are used, cap their window (per-subagent `autoCompactWindow` = 100000) so they stay in the cheap ≤100K price band.
- Running the main orchestrator on Sonnet 5.5 rather than Opus 5.5 halves the cache-read price per token ($0.10 vs $0.20/MTok). Opus could be reserved for script writing or review via subagents with `model: opus`.

### Gaps
- No official quantitative data on token-use differences between effort levels.

## 9. MCP tool-definition overhead and deferred tool loading

### Takeaway
MCP tools are deferred by default (tool search): only names and server instructions enter context, and the tool list is frozen at the first request, so mid-session connects don't break the cache. Connected servers still add names and instructions to every request. Anthropic recommends disabling unused servers and preferring CLI tools.

### Cited Findings
- "MCP tool definitions are deferred by default, so only tool names and server instructions enter context until Claude uses a specific tool… Prefer CLI tools when available… they don't add any per-tool listing… Disable unused servers: Run `/mcp`." — [Manage costs](https://code.claude.com/docs/en/costs)
- "Connected servers add their tool names and instructions to the context even when you're not using them, so it's worth turning off the ones you don't need." — [Best practices](https://code.claude.com/docs/en/best-practices)
- `ENABLE_TOOL_SEARCH`: unset/`true` defers MCP tools; `auto` defers once definitions reach 10% of context; `auto:N` sets a custom %; `false` loads all upfront. — [Environment variables](https://code.claude.com/docs/en/env-vars)
- With tools deferred, "Claude Code keeps the tool list from the conversation's first request for the whole conversation, so a server connecting or disconnecting mid-session doesn't disturb anything already cached." — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- Deferred stubs (`defer_loading: true`) keep the prefix stable: "The same stubs stay in the same order." — [Prompt caching is everything](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)
- Subagents can carry their own inline `mcpServers` to keep those descriptions out of the main context. — [Subagents](https://code.claude.com/docs/en/sub-agents)
- Long MCP calls auto-background after 120000 ms (`CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS`). — [Environment variables](https://code.claude.com/docs/en/env-vars)

### Inferences
- This workspace has many claude.ai connectors attached (several hundred deferred tool names plus long server-instruction blocks) that are unrelated to the pipeline. Their names and instructions sit in every main-session request. Disabling them for this project (`/mcp`, or a project-scoped MCP config) shrinks the fixed prefix.

### Gaps
- No official per-tool token figure for a deferred stub was found.

## 10. Cost tracking (/usage, /cost, /context, OpenTelemetry) and the "manage costs" practices

### Takeaway
The current command is `/usage`, which includes session cost, the prompt-cache line, plan attribution and fixable recommendations. `/context` gives a live context breakdown, `/insights` gives workflow analysis, the statusline can show context and cache fields, and OpenTelemetry (`CLAUDE_CODE_ENABLE_TELEMETRY=1`) exports per-session token and cache metrics. Anthropic's published practice list: clear between tasks, focused compaction, right model, fewer MCP servers, code-intelligence plugins, hooks and skills for preprocessing, CLAUDE.md→skills, lower effort, subagents for verbose ops, specific prompts, plan mode, early course-correction.

### Cited Findings
- `/usage` Session block: estimated cost (list price), per-model input, output, cache read and cache write tokens. `Prompt cache (main)` line (v2.1.251+). Plan attribution and recommendations, with a 24h/7d toggle. `f` to fix (v2.1.305+). Loops rows for heavy `/loop` tasks (v2.1.242+). — [Manage costs](https://code.claude.com/docs/en/costs). *Outdated-advice flag: older guides cite `/cost`; current docs document `/usage` for session cost.*
- `/context` gives a "live breakdown by category with optimization suggestions". — [Context window](https://code.claude.com/docs/en/context-window)
- `/insights` writes an HTML report on up to 200 unseen sessions to `~/.claude/usage-data/report.html` (it uses tokens itself). — [Manage costs](https://code.claude.com/docs/en/costs)
- The statusline `current_usage` includes `cache_creation_input_tokens`/`cache_read_input_tokens`, and there is a `prompt_cache` object. — [Prompt caching in Claude Code](https://code.claude.com/docs/en/prompt-caching)
- OpenTelemetry "is the only option that streams per-user token and cost metrics into your own observability stack in near real time". It reports cache read and creation tokens per user and session. Enable with `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus standard `OTEL_*` exporter vars (set in shell or user settings, not project settings). — [Manage costs](https://code.claude.com/docs/en/costs); [Environment variables](https://code.claude.com/docs/en/env-vars)
- `-p --output-format json` returns `total_cost_usd` (client-side estimate). — [Headless](https://code.claude.com/docs/en/headless)
- Background token usage: session recap, idle compaction and prompt suggestions (turn off with `promptSuggestionEnabled`/`awaySummaryEnabled` settings, `idleCompaction: false`). — [Manage costs](https://code.claude.com/docs/en/costs); [Settings reference index](https://code.claude.com/docs/en/settings-reference)
- Reference averages (enterprise, API billing): ~$13 per developer per active day; $150–250/month; under $30/day for 90% of users. — [Manage costs](https://code.claude.com/docs/en/costs)
- Code-intelligence (LSP) plugins reduce file reads ("a single 'go to definition' call replaces… a grep followed by reading multiple candidate files"). — [Manage costs](https://code.claude.com/docs/en/costs)
- Context-engineering principles: "the smallest set of high-signal tokens"; just-in-time retrieval via lightweight identifiers (paths, queries); structured note-taking (NOTES.md) outside the window; token-efficient tools. — [Effective context engineering (Sep 29, 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Lessons from the Claude Code team: "Use messages, not system prompt edits"; "Don't change tools or models mid-conversation"; "Monitor cache hit rate like uptime." — [Prompt caching is everything (Apr 30, 2026)](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything/)

### Inferences
- Measuring before and after a redesign: on the subscription, `/usage` (7-day attribution plus recommendations) and the `Prompt cache (main)` line are free, built-in, and enough to verify that average context per request falls. OpenTelemetry to a local collector gives per-request granularity at zero cost.

### Gaps
- The Claude Code CHANGELOG (anthropics/claude-code) was not fetched in this pass. Version gates above come from the docs pages' own "requires vX" notes.
- The `/cost` command's current status (alias vs removed) was not confirmed.
