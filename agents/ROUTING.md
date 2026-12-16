---
updated: 2026-12-02
---
# How my routing works

## Fable override (13 Nov 2026)
My Fable usage resets, so Fable is the model for everything. Read every Haiku, Sonnet or Opus entry below as Fable, for the chat and for workers (Agent tool `model: fable`). Effort levels, output caps and checkers stay as written. The only wrong chat model is one that is not Fable. The agent files in this folder still pin their old models until they are edited.

**Goal:** every task runs on the cheapest model that does it well. Quality first, then token cost, then speed.

## The one thing to understand first
A skill cannot change the model it runs on. The chat (or Cowork session) runs on whatever I pick in the model picker. So routing happens in two places only:
1. **Me, at the start of a chat:** pick the chat model from the table below. Opus only when the chat needs judgement.
2. **Subagents:** each agent file pins its own model and effort. The orchestrator hands mechanical work down to them.

Subagents run in Cowork and Claude Code, not plain chat. In plain chat the skill does those steps itself, briefly.

## Roles
| Role | Model | Does | Never does |
|---|---|---|---|
| Orchestrator | Opus 5.5 (Fable 5.1 only for council verdicts, hard theses, system design) | plans, judges, writes the final piece in one voice, decides | fetching, formatting, bulk reading, vault/Mac tidying |
| Researcher / red-team / editor | Sonnet | web research, adversarial review, humanize and trim | final calls, the thesis |
| Fetch / verify / summarise / file | Haiku | data pulls, fact-checks, PDF digests, vault edits | analysis, opinions |

## Routing table
| Task | Pick chat model | Workers (model · effort) | Max output | Checked by |
|---|---|---|---|---|
| Quick fact / one number | Haiku | none, 1 search | 3 lines | source link |
| "gm" morning brief read-out | Haiku | none | 5 lines | none |
| Generate the morning brief (scheduled) | Sonnet | web-researcher only if a gap | 1 page | none |
| Quick market take (<300 words) | Sonnet | none, ≤3 searches | 300 words | sourced or "estimate" |
| Research note (LinkedIn / interview) | Opus · high | web-researcher S·med ×≤2, fin-data-puller H·low | 2 pages | red-team S·high, fact-checker H·med |
| Markets note (desk note + ledger) | Opus · high | same as above, pdf-summariser H·low for broker notes | Claude Doc | red-team, fact-checker |
| Stock screen (3 names) | Sonnet · med | none | 9 lines | Max |
| Full stock pitch | Opus · high | fin-data-puller H·low, model-builder, red-team S·high | deck outline + model | fact-checker H·med, script maths |
| Cover letter / application answer | Opus · med | web-researcher S·med once per firm (cached brief) | 1 page | LFIS checklist, Max |
| CV tweaks | Sonnet · med | none | 5 lines | Max |
| Interview / HireVue prep | Sonnet · med (Opus for superdays) | none (uses Firm Brief) | ≤60s per answer | Max out loud |
| Outreach batch | Sonnet · med | web-researcher S·med ×2 for targets | 60–100 words/email | script word count + source URL |
| Follow-ups / reply drafts | Haiku | none | 50 words | Max |
| Council (quick) | Opus · high | none | 1 screen | Chairman |
| Council (full) | Opus · high (Chairman only) | 5 advisors S·med, 2 at a time | 8 bullets each | cross-review |
| Long PDF / filing / broker note | any | pdf-summariser H·low | 400 words + page refs | fact-checker if numbers get quoted |
| Vault upkeep (dates, Inbox, rows) | Haiku | vault-updater H·low | diff summary | Max approves deletes |
| Data pull | any | fin-data-puller H·low | table | fact-checker on final draft only |
| System / skill design | Opus · high | none | as needed | Max |

## Model economics (list prices per MTok in/out, platform.claude.com/docs/en/about-claude/pricing, 2 Nov 2026)
| Model | Price | Ratio vs Sonnet |
|---|---|---|
| Fable 5.1 | $10 / $50 | 5x |
| Opus 5.5 | $4 / $20 | 2x |
| Sonnet 5.5 | $2 / $10 | 1x |
| Haiku 5.5 | $0.10 / $0.50 (≤100k prompt) | 1/20 |
Plan usage is not billed per token, but the same ratios drive how fast the usage meter drains. Consequences: Haiku does everything mechanical (it is 20x cheaper than Sonnet, not 3x as before); Opus is a cheap upgrade from Sonnet for judgement; Fable is reserved. Cache reads are 0.05–0.1x, so a long stable prefix (Project docs, skill text) is nearly free after the first hit; never put the variable part (ticker, question) before it.

## Context rules
- Index first, then only the 1–2 notes the task needs. Never load a folder.
- A subagent gets the task, the paths it needs and the output format. Nothing else, not the chat history.
- Bulky output goes to `_scratch/`. The orchestrator reads the summary, opens the file only if it must.
- Delegate only when the work is mechanical **and** either bulky (would drag several pages into the main thread) or parallel. Each subagent starts cold and re-reads its own setup, so a two-line lookup is cheaper inline.
- Max 2 subagents in parallel. No nesting.
- A subagent's first request cannot read the parent's cache and it re-loads CLAUDE.md, so a brief under ~10 lines beats a long one.
- Skills must not carry a `model:` field (it forces a model switch = cache miss). Pin models in agent files only.
- /clear between tasks (free). /compact only to continue the same task, at a natural break, with a focus line; /rewind to abandon a path.
- CLAUDE.md edits do not bust the cache but only apply after /clear or restart.

## Cache rules
- Stable text at the top (skill rules, agent instructions), variable input last (ticker, question, paths).
- Same brief template for every subagent call, so the prefix repeats.
- Don't edit Project docs or instructions mid-session. Changing a doc busts the cache for every chat in the Project. Batch ledger updates at the end.

## Instruction rules
- Outcome first: one line on what "good" looks like.
- Every skill and agent ends with **Done when** so it stops instead of padding.
- Absolutes only for hard rules, each with its reason (sourcing, compliance, never overwrite notes).

## Subagent brief template
```
[stable] Role and rules live in the agent file. Do not restate them.
TASK: <one sentence>
INPUTS: <paths or tickers>
RETURN: <table | ≤N words> to chat; full output to <_scratch/path>
DONE WHEN: <condition>
```

## Measuring it
See `iteration/usage-log.md`. Log usage per task for two weeks, compare against the Opus-only baseline.

## Gemini (added 2 Dec 2026)
Claude orchestrates; Gemini is a worker called by terminal, on Max's Google student plan (no API key, no Claude usage).
- Call: `ai-research-workflow/bin/gem "<prompt>"` (read-only) or `gem -w "<prompt>"` (writes: file edit tool only, append-only, named files only). Default model gemini-4-neon-high (beat hydrogen-high on the 2 Dec red-team test); `GEM_MODEL=gemini-4-neon-xhigh` for the hardest jobs. Every call loads `handoffs/STANDARD.md` (the quality bar).
- Job packet: copy `handoffs/TEMPLATE.md` to `handoffs/YYYY-MM-DD-<slug>.md`, fill it, then `gem -w "Do the job in <path>. Write your answer under its ## Result heading in that file only."` Claude then diffs the file (additions only, below Result) and runs the packet's verification.
- Writes allowed: `_scratch/`, `handoffs/` packets, and on project notes only Handoff log lines and `## Result` blocks. Anything else needs Max.

| Job | Send to | Check |
|---|---|---|
| Lecture recordings, YouTube, audio, long video | Gemini app/web (terminal is text) | Claude spot-checks 2 claims |
| Image / video generation | Gemini app, or `gemini-api` once Max adds a key and the price is confirmed | Max |
| Study notebooks, quizzes for exams | Gemini | Max |
| Search across Gmail/Drive on [personal Google account] | Gemini | Claude opens the source |
| Second opinion on a finished note or thesis | `gem "Review <path> as red team"` | log what it caught vs Claude's red-team |
| Bulk reading or listing across vault notes | `gem` packet | count/quote spot-check |
| Theses, pitches, valuation, anything in Max's voice, applications, browser/Mac tasks | Claude only | as above |

Failure rule: if `gem` prints "authentication required", hangs past its timeout or returns nothing, report it to Max and do the job on Claude. Never guess Gemini's answer.
