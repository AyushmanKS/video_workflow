# Claude Code subscription usage limits and token-reduction case studies (as of 2026-11-30)

Context for the report writer: the user hit their weekly limit mid-week while running a long automated content pipeline. Their stats: about 8.6k requests, average context 430–530k tokens per request, mostly cache re-reads. Every claim below has an inline source. Items marked UNVERIFIED are self-reported or come from secondary sources.

## Q1. How do Claude Code subscription limits work in 2026 (5-hour window, weekly caps, model weighting, cache reads, long context)? What happens at the limit?

### Takeaway
Pro and Max have a rolling five-hour session limit and a weekly limit, and both are shared with claude.ai chat. Max also has a separate weekly limit for the Fable model. Anthropic's own docs say Claude Code re-sends the full conversation on every request and that cache re-reads draw on usage at the cached token rate. That rate is cheap per token (0.05x input on Opus 5.5 and Sonnet 5.5), but it is not free. So an average context of about 480k tokens over 8.6k requests is billions of cache-read tokens, and that is the dominant cost. Anthropic does not publish the exact formula that converts tokens into plan usage.

### Cited Findings
**Limit structure (current help article, dated Oct 30, 2026)**
- "Pro and Max plans have a five-hour session limit and a weekly limit." Max also has a separate weekly limit for Fable. Ultra has a weekly limit, and verified Ultra accounts have no five-hour limit. All limits are shared across Claude and Claude Code. The article publishes no token or hour quantities. — [Anthropic Help Center: Using Claude Code with your Pro or Max plan](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- Claude Code docs describe the subscription allowance as a "rolling five-hour window and a weekly window," shared with Claude chat and Cowork. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- A session or weekly limit applies across all models, so `/model` does not restore access. Only the model-specific messages ("You've hit your Opus limit" or "Sonnet limit") can be worked around by switching to another model family. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)

**History: how the rules changed over time**
- Weekly limits were announced on Jul 28, 2025 and took effect on Aug 28, 2025. There were two weekly caps, an overall cap and an Opus-specific cap. Anthropic's estimates were Pro at 40–80 h of Sonnet 4 per week; Max $100 at 140–280 h of Sonnet 4 and 15–35 h of Opus 4; Max $200 at 240–480 h of Sonnet 4 and 24–40 h of Opus 4. Fewer than 5% of subscribers were expected to be affected. The stated target was people running Claude Code "continuously in the background, 24/7." — [TechCrunch, Jul 28 2025](https://techcrunch.com/2025/07/28/anthropic-unveils-new-rate-limits-to-curb-claude-code-power-users/)
- The Oct 2026 help article names only a Fable-specific weekly limit on Max. It does not name an Opus-specific one, so the 2025 Opus cap appears to have been replaced. — [Help Center](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan). This is an inference from wording, so confirm it in `/usage`.
- A temporary +50% weekly-limit promotion ran in mid-2026. Its dates differ between sources (May 13 to Jul 19, 2026 per one secondary source; Sep 13, 2026 per another). — [Help Center promo article](https://support.claude.com/en/articles/15910845-claude-code-may-july-2026-weekly-limits-promotion) (title only seen in search results). UNVERIFIED end date.
- **Apr 2026 drain incident (official).** A Mar 26 change cleared old reasoning on every turn instead of once, which caused repeated cache misses and "usage limits draining faster than expected." It was fixed Apr 10 (v2.1.101), all related issues were resolved by v2.1.116 (Apr 20), and usage limits were reset for all subscribers on Apr 23, 2026. Separately, the default effort was lowered from high to medium on Mar 4, partly to help usage limits, and reverted on Apr 7. — [Anthropic engineering postmortem](https://www.anthropic.com/engineering/april-23-postmortem)
- In Jun 2026, Anthropic acknowledged a bug that showed an incorrect weekly limit to about 3% of Max and Pro users, and reset those limits. — secondary: [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/5428/claude-code-weekly-usage-limit-bug-3-percent). UNVERIFIED (primary not fetched).

**Do cache reads count? At what weight?**
- From the official docs, on why usage climbs in a long session: "Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results. With prompt caching, Claude Code re-reads that history at the cached token rate, so a one-line question in a session that has been open all day still draws usage for the whole conversation." — [Claude Code docs: Manage costs, "Why usage climbs in a long session"](https://code.claude.com/docs/en/costs)
- The same docs list other drivers: cache misses after a break longer than the TTL (full context reprocessed), scheduled tasks and `/loop` (full context sent each fire), cross-session messages, goal check-ins, subagents and workflows (each sends its own requests), and compaction (`/compact` reads the whole conversation it summarizes). — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- API list prices, which show the relative weights. Opus 5.5 is $4 input, $5 for 5m cache writes, $8 for 1h cache writes, $0.20 for cache reads, and $20 output per MTok. Sonnet 5.5 is $2, $2.50, $4, $0.10, $10. Haiku 5.5 is $0.10, $0.125, $0.20, $0.01, $0.50 for prompts up to 100k tokens, and $0.50, $0.625, $1, $0.05, $2.50 for prompts over 100k. Cache reads are 0.05x input on Opus 5.5 and Sonnet 5.5 and 0.1x on most other models. 5m writes are 1.25x and 1h writes are 2x. — [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude 4.7 and later models use a tokenizer that produces about 30% more tokens for the same text. — [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- **Community dispute.** Several GitHub reports allege that cache reads were metered at full input rate against plan quota. Issue #45756 (Apr 9, 2026, Max 5x, Opus 4.6 1M) measured 2,715 calls, 1,044M cache-read tokens, 16.8M cache-write tokens and 1.15M output tokens in one 5-hour window, with a peak context of 966k. — [GitHub #45756](https://github.com/anthropics/claude-code/issues/45756). Anthropic (Boris Cherny, Apr 12, 2026) did not confirm full-rate metering. He named the top causes as "Prompt cache misses when using 1M token context window are expensive… if you leave your computer for over an hour then continue a stale session, it's often a full cache miss" and "large number of skills, or running many agents or background automations." He suggested `CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000` and said Anthropic was "investigating defaulting to 400k context." — [GitHub #45756 comment](https://github.com/anthropics/claude-code/issues/45756)
- Search snippets of mirrored issues allege full-rate cache-read counting, for example "Opus 4.6 cache_read tokens counted at full rate… Max 20x" and "70M cache read tokens counted against quota." — [claudeissues.com mirror #59872](https://claudeissues.com/issue/59872-opus-4-6-cache-read-tokens-counted-at-full-rate-despite-cache-hits-on-max-20x), [#75290](https://claudeissues.com/issue/75290-bug-max-5x-plan-70m-cache-read-tokens-counted-against-quota-62-day-on-a-100-mont). UNVERIFIED: the mirror was unreachable, and these are user hypotheses, not confirmed.
- Late 2026 reports of faster weekly drain:
  - #97398 (Sep 26, 2026): "the previous week took 9,352 responses to reach 100%… This week 715 responses already show 24%… about 93 responses per 1% before and about 30 now," with an average context of 273k vs 252k and ~70k startup context. — [GitHub #97398](https://github.com/anthropics/claude-code/issues/97398). Open, with no staff reply seen.
  - #99204 (Oct 3, 2026): "Max 5x: weekly limit drains ~15%/day on Opus 5.5 (medium) with light use."
  - #105621 and #100746 (Oct 2026): faster drain since mid-October.
  - #111837 (Nov 23, 2026): Ultra drain attributed to "Other usage." — [GitHub issue search, anthropics/claude-code](https://github.com/anthropics/claude-code/issues?q=weekly+limit+drained) (titles only).

**What happens at the limit and fallback options**
- **Grace allowance.** At the five-hour limit mid-response, Claude Code may finish the current step and show "Usage limit reached · wrapping up." The allowance is small and counts toward the weekly limit. Pro gets it once per week; Max can get it at each five-hour limit. — [Help Center](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- **Options at the limit.** Pro can upgrade to Max, Max can upgrade to Ultra; both can enable usage credits, buy API credits through the Console (standard API rates), or wait for the reset. Monthly API credits included with Max or Ultra can't be used in Claude Code. — [Help Center](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- **Auto-continue.** Claude Code v2.1.234+ can wait and automatically continue an interrupted task after the reset (`/rate-limit-options`, setting `autoContinueAtUsageLimit`). — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- **Zero-cost options for this user.** Under the zero-cost constraint, the only free options are waiting for the reset, auto-continue after the reset, and switching models when the limit hit is model-specific (Fable on Max). Usage credits and API keys cost money. — inference from the sources above.

### Inferences
- **Rough load estimate.** 8.6k requests × ~480k average context ≈ 4.1B input tokens, nearly all cache reads. At Opus 5.5 list rates ($0.20/MTok) that is about $825 of API-equivalent cache reads. At Sonnet 5.5 ($0.10/MTok) it is about $410. This excludes output and cache writes. Anthropic does not publish how plan usage maps to API-equivalent cost, so treat this only as a relative weight. Even so, it shows that context size × request count is the main lever. Halving the average context roughly halves the dominant term.
- **Benchmark.** In #97398, a user hit 100% weekly at 9,352 responses with an average context of 273k. The owner hit the limit at about 8.6k requests with roughly 1.6–1.9x larger context. That is consistent with the limit tracking cache-read volume (one anecdote; the plan in #97398 is unknown).
- **Cheapest levers.** By list price, output costs 100x a cache read on Opus 5.5 and Sonnet 5.5, and a cache miss (1h write) costs 40x a read. So the cheapest structural wins are fewer requests carrying huge context, fewer cache misses (avoid model and effort switches, avoid stale-session resumes) and shorter output and thinking.

### Gaps
- Anthropic does not publish the exact weighting of cache reads, writes and output, or of Opus vs Sonnet vs Haiku, toward Pro and Max limits, and it gives no token quantities for 2026 limits. I found no official statement confirming or denying full-rate cache-read metering.
- Whether Opus 5.5 consumes plan usage faster than Sonnet 5.5 in proportion to API price is undocumented for subscriptions. The 2025 hour estimates imply Opus used roughly 5–10x more allowance than Sonnet, but that was for the Opus 4 era.
- No reply from Anthropic staff was found on the Sep–Nov 2026 faster-drain issues.

## Q2. Does a 1M-context model or a very long session cost more per request? What is the effect of auto-compaction thresholds?

### Takeaway
There is no per-token long-context surcharge on Opus or Sonnet 4.6 and later. Haiku 5.5 is the exception: it costs 5x more once a prompt exceeds 100k tokens. But each request re-reads the whole context, so cost per request scales linearly with context size. Native-1M models (Opus 4.7+, Sonnet 5+, Fable, Haiku 5.5) auto-compact only at about 967k by default, which lets sessions grow to the 430–530k average the user sees. Lowering the auto-compact window is the documented fix, and Anthropic itself recommended it.

### Cited Findings
- "Claude 4.6 and later models (except Claude Haiku 5.5)… include the full 1M token context window at standard pricing. (A 900k-token request is billed at the same per-token rate as a 9k-token request.)" — [Claude API pricing: Long context](https://platform.claude.com/docs/en/about-claude/pricing)
- Haiku 5.5 is priced by prompt length, and a request whose prompt is over 100k tokens pays the higher prices. Prompt length "counts all of its input tokens, including cache reads and cache writes." — [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- The `opus[1m]` variant of Opus 4.6 is included with Max, Ultra, Team and Enterprise, but `sonnet[1m]` (Sonnet 4.6) requires usage credits on every subscription plan. Fable, Sonnet 5+, Haiku 5.5 and Opus 4.7+ run with 1M by default. — [Claude Code docs: Model configuration](https://code.claude.com/docs/en/model-config)
- **Default compaction.** Models with a native 1M window "compact before the window fills, at about 967K tokens by default." Sonnet and Opus 4.6 without extended context compact at 200K. — [Claude Code docs: Model configuration](https://code.claude.com/docs/en/model-config)
- **Ways to lower the threshold:**
  - `/autocompact 200k` (saved per model)
  - `"autoCompactWindow": 200000` in settings.json
  - `claude --autocompact`
  - `CLAUDE_CODE_AUTO_COMPACT_WINDOW=200000`, which takes precedence; the minimum is 100k
  - `CLAUDE_CODE_DISABLE_1M_CONTEXT=1`, which treats native-1M models as 200K
  - A per-subagent auto-compact window is also supported

  — [Claude Code docs: Model configuration](https://code.claude.com/docs/en/model-config)
- **Compaction cost.** Compaction "replaces your message history with a summary." While the cache is warm, the summarization request reads from cache, so it costs "a fraction of what the context size suggests." After a break longer than the TTL, it reprocesses the history uncached. Running `/compact` at natural breaks is recommended; `/clear` costs nothing. — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching)
- **TTL rules.** On a subscription within plan usage, the main conversation gets a 1h cache TTL. Subagents, workflows, compaction and similar requests get 5 minutes. Going over into usage credits drops the main conversation to 5 minutes. The TTL is configurable with `promptCacheTtl` / `subagentPromptCacheTtl` (v2.1.242+). — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching)
- **Cache invalidators (one-time full re-read):** switching models (including `opusplan` toggles and skills with a `model:` field), changing effort on older models, toggling fast mode, adding or removing MCP servers when tool search is off, compaction, an image batch being evicted, and the first session after a Claude Code upgrade. Editing CLAUDE.md mid-session, invoking skills, spawning subagents and `/rewind` keep the cache. — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching)
- Boris Cherny (Anthropic, Apr 12, 2026): "Prompt cache misses when using 1M token context window are expensive… we… are investigating defaulting to 400k context instead… try: `CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000 claude`." — [GitHub #45756](https://github.com/anthropics/claude-code/issues/45756)
- On cache TTL, Boris Cherny (Apr 13, 2026) said a 1h cache "costs more for cache writes, and less for cache reads", that subagents are kept at 5m because they are rarely resumed, and that the 1h default was being rolled out selectively. This followed a user analysis of 119,866 calls claiming a TTL regression from 1h to 5m in Mar 2026 raised cache-creation cost by 20–32%. — [GitHub #46829](https://github.com/anthropics/claude-code/issues/46829)
- **Images.** The API limits images per request. When the limit is reached, Claude Code evicts a batch of the oldest images, and "the next request reprocesses the conversation from the earliest of those messages onward." — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching). Images are billed as input tokens by resolution; see [vision docs](https://platform.claude.com/docs/en/build-with-claude/vision#evaluate-image-size), which I did not fetch for the formula.

### Inferences
- In this pipeline, image review (rendered frames and Finder screenshots) both adds image tokens that are re-read on every later turn and can trigger image-eviction cache rebuilds. Reviewing frames in a subagent or a fresh session keeps them out of the long main context.
- Setting the auto-compact window to 200–300k would cap the average context at roughly half of today's 430–530k. The cost is more frequent compaction events, which are cheap while the cache is warm.

### Gaps
- There is no official per-image token figure in the fetched pages.
- Whether a lower auto-compact threshold hurts pipeline task quality is not measured anywhere I found.

## Q3. Published case studies with before and after numbers

### Takeaway
Hard, reproducible public before-and-after studies are scarce. The most rigorous data comes from users' own JSONL analyses in GitHub issues and from Anthropic's docs and engineering statements. Popular blog figures (63%, 65%, 90%) are mostly single-test or unverified. The strongest-evidenced levers are smaller context per request (clear or compact between tasks, a lower auto-compact window), fewer cache misses, moving verbose work into subagents on cheaper models, and trimming tool output with hooks.

### Cited Findings
- **Official (Anthropic docs):**
  - A hook that greps a 10,000-line log for ERROR instead of reading it whole reduces context "from tens of thousands of tokens to hundreds."
  - The docs provide an example PreToolUse hook that pipes test output through `tail -n 100`.
  - "Aim to keep CLAUDE.md under 200 lines."
  - Move workflow-specific instructions into skills, which load on demand.
  - Agent teams use "approximately 7x more tokens than standard sessions" when teammates run in plan mode.
  - Use `model: haiku` for simple subagents, or `CLAUDE_CODE_SUBAGENT_MODEL`.

  — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs), [Model configuration](https://code.claude.com/docs/en/model-config)
- **Official averages.** Enterprise Claude Code use averages about $13 per developer per active day and $150–250 per month, and stays below $30 per active day for 90% of users. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- **Official, effort.** Thinking tokens are billed as output. Opus 5.5, Sonnet 5.5 and Haiku 5.5 default to `medium` effort and always use extended thinking, and `/effort low` reduces thinking. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs), [Model configuration](https://code.claude.com/docs/en/model-config)
- **User measurement (#45756).** A heavy 5h window used 1,044M cache-read tokens vs 1.15M output and 8.9k uncached input, so cache reads were about 99.9% of token volume. A moderate 1.5h window used 23.2M cache reads with a peak context of 182k vs 966k. That shows how peak context drives volume. — [GitHub #45756](https://github.com/anthropics/claude-code/issues/45756)
- **User measurement (#46829).** Across 119,866 API calls (Jan–Apr 2026, two machines), the shift from 1h to 5m TTL was associated with a 20–32% increase in cache-creation cost. Anthropic said the trade-off is usage-dependent. — [GitHub #46829](https://github.com/anthropics/claude-code/issues/46829)
- **User measurement (#97398).** Responses per 1% of the weekly limit fell from ~93 to ~30 week over week with an unchanged workflow (average context 252k→273k). That shows limit drain can change for reasons outside the user's control. — [GitHub #97398](https://github.com/anthropics/claude-code/issues/97398)
- **CLAUDE.md "response style" terse rule.** The author reports "~70% fewer output tokens" on one task and 40–60% shorter output in general. The 63% headline is borrowed from an HN thread. There is no formal method; it was a single A/B task. — [DEV: How I cut Claude's token usage by 63%](https://dev.to/subprime2010/how-i-cut-claudes-token-usage-by-63-with-one-claudemd-change-gho). Weak evidence.
- **Counter-evidence on terse output (official).** An Apr 16, 2026 system-prompt change capping text at ≤25 words between tool calls and ≤100 words in final responses "hurt coding quality" (a 3% eval drop for Opus 4.6 and 4.7) and was reverted on Apr 20. — [Anthropic postmortem](https://www.anthropic.com/engineering/april-23-postmortem)
- **Other blog claims, from search snippets only (UNVERIFIED):**
  - A 3,847-token CLAUDE.md compared against a 312-token one. — [Firecrawl blog](https://www.firecrawl.dev/blog/claude-code-token-efficiency)
  - A 100→35-line CLAUDE.md raised the cache-read ratio from 89% to 95%. — [Leanpub sample PDF](https://s3.amazonaws.com/samples.leanpub.com/claude-code-token-savings-sample.pdf)
  - Plan mode reduced average tokens per task from 124,573 to 47,291 (−62%), from an unsourced "internal study." — [DEV: hyper-optimise Claude Code](https://dev.to/andrei_nita/how-to-hyper-optimise-claude-code-the-complete-engineering-guide-1eh3)
  - A 65% cut from a lean file-index structure. — [DEV](https://dev.to/aslammhdms/i-cut-my-claude-code-token-usage-by-65-with-a-simple-file-structure-change-1hmk)
  - "Spotify reduced Claude Code token usage by 90%" by routing non-reasoning tasks to a cheaper model. These are LinkedIn reposts with no primary Spotify source found. — [LinkedIn repost](https://www.linkedin.com/in/aksh9)
  - Additional tips lists without measurements: [AutoScout24 tech blog](https://tech.autoscout24.com/blog/posts/3-techniques-to-reduce-token-consumption-claude-code-codex/), [Composio](https://composio.dev/blog/ways-to-cut-token-consumption-in-claude-code), [KDnuggets](https://kdnuggets.com/7-practical-ways-to-reduce-claude-code-token-usage)
- **Subagents are not automatically cheaper.** Each subagent has its own system prompt, so its first request does not read the parent's cache, and it gets a 5m TTL. A fork, by contrast, inherits the parent context and reads its cache. — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching). Their benefit is keeping verbose output out of the main context. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- **Headless runs.** Non-interactive `-p` runs are in the main-conversation TTL bucket (1h on a subscription). — [Claude Code docs: Prompt caching](https://code.claude.com/docs/en/prompt-caching). No measured before-and-after study of headless scripts was found.

### Inferences
- **Estimated impact for this pipeline (owner's numbers, my reasoning).** Ranked by expected effect on weekly-limit hits:
  1. Cap the context: auto-compact window at 200–300k, `/clear` or a fresh session per pipeline stage or episode. Expect roughly 40–60% fewer cache-read tokens if the average falls from ~480k to ~200k.
  2. Move heavy non-reasoning steps (progress polling, log reading, render monitoring) into deterministic scripts or Haiku and Sonnet subagents, and avoid polling the main session. Each poll of a 480k context costs as much as a full turn.
  3. Avoid cache-busting: no mid-session model or effort switches on older models, no resuming stale sessions after more than 1h (use `/clear`), and do not let `/loop` or scheduled tasks fire on a huge context.
  4. Use hooks to trim Bash output (ffmpeg and render logs).
  5. Trim CLAUDE.md and auto-memory and move detail into skills. This is a smaller effect because these files are cached, but they are re-read on every request.
- Output-terseness rules save output tokens, but output is a small share of volume in a cache-read-dominated workload, and over-terse prompts measurably hurt quality per Anthropic's postmortem.

### Gaps
- I found no rigorous, independently reproduced before-and-after study for "fresh session per task," "avoid screenshots" or "headless scripts" with plan-limit percentages.
- The Firecrawl, Leanpub and DEV figures were seen only in search snippets and were not fetched or verified.

## Q4. Recommended monitoring routines

### Takeaway
Use `/usage` as the authoritative in-product view: plan bars, 24h and 7d attribution by skill, subagent, plugin and MCP, recommendations with an `f`-to-fix shortcut, heavy loops and prompt-cache hit stats. Add a status-line context meter and ccusage `blocks` and `daily` for local token accounting. Cross-check local estimates against `/usage`, because local tools cannot see the server's weighting.

### Cited Findings
- `/usage` on Pro, Max and Ultra shows:
  - Plan usage bars.
  - An attribution breakdown (skills, subagents, plugins, MCP servers as % of usage).
  - Recommendations covering ≥10% of recent usage, for example "Trim ~/code/api/CLAUDE.md · 49k tokens per request" or "Compact before you step away."
  - Heavy `/loop` and scheduled-task rows (v2.1.242+).

  `d`/`w` toggles 24h and 7d, and `f` applies the fixable recommendations (v2.1.305+). The figures are approximate, come from local history only, and exclude claude.ai and other devices. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- The `/usage` "Prompt cache (main)" line shows the share of input from cache, misses with likely cause (v2.1.260+), expected rebuilds, and warm or cold status with TTL (v2.1.251+). Status-line scripts can read the `prompt_cache` and `current_usage` objects (`cache_creation_input_tokens`, `cache_read_input_tokens`). — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs), [Prompt caching](https://code.claude.com/docs/en/prompt-caching)
- `/status` shows the remaining allocation, and warnings appear as you approach a limit. — [Help Center](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- `/insights` produces an HTML report on recent sessions, but it consumes plan usage itself. `/context` shows what is filling the context. — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- Background token users that can be turned off: session recap, idle compaction (`idleCompaction: false`), prompt suggestions, and goal check-ins (`CLAUDE_CODE_GOAL_CHECKIN_MINUTES=0`). — [Claude Code docs: Manage costs](https://code.claude.com/docs/en/costs)
- ccusage provides `daily`, `weekly`, `monthly`, `session`, `blocks` (5-hour windows) and a beta `statusline`, and tracks cache-creation and cache-read tokens separately. Costs are computed in USD from list prices. — [ccusage GitHub](https://github.com/ryoppippi/ccusage)
- Raw per-request usage (input, output, cache creation, cache read and model) is in `~/.claude/projects/*/*.jsonl`. GitHub reporters used these files to compute their figures. — [GitHub #45756](https://github.com/anthropics/claude-code/issues/45756), [#46829](https://github.com/anthropics/claude-code/issues/46829)

### Inferences
- **Suggested routine for this owner:**
  - Before each pipeline run, check `/usage` (7d view) and keep the weekly bar below a daily budget of about 100/7 ≈ 14% per day.
  - During long runs, show context size and cache hit rate on the status line.
  - After each episode, run `ccusage daily` and `ccusage blocks` to see the token mix and requests per episode, and act on `/usage` recommendations of 10% or more.
  - Treat local dollar estimates as relative only.

### Gaps
- No official mapping exists from local token counts to the server-side % bars, so local tools cannot predict the exact moment the limit is hit.
- ccusage docs did not confirm a block-projection feature in the fetched README.
