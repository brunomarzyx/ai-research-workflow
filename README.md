# ai-research-workflow

How I use AI for markets research and recruiting. I'm a second-year Economics & Finance student at Loughborough, I've traded US index futures, FX and crude on my own account since 2022, and I sit on the Loughborough Student Managed Fund as a Real Assets Analyst. Everything in this repo is what I actually run day to day, not a course project.

## What's in it

| Folder | What it is |
|---|---|
| `skills/` | 20 Claude skills I wrote, grouped below |
| `agents/max-finance-agents/` | A Claude plugin with seven worker subagents (data puller, fact-checker, PDF summariser, vault updater, web researcher, red team, editor) |
| `agents/ROUTING.md` | Which model does which job, and why (refreshed Dec 2026) |
| `handoffs/` | The written standard every handed-off job is checked against, and the packet template |
| `bin/` | `gem` (calls Gemini headless on my Google sign-in, no API key), its keep-alive, and `thesis-watch`, which checks open theses against their kill levels |
| `dashboard/` | A stdlib-only localhost page that logs which model each task was routed to |
| `prompts/` | My Claude and Claude Code preferences, the same setup ported to ChatGPT and Gemini (including Gems for five skills), and a long project prompt built with `prompt-improver` |
| `tools/humanize-eval/` | A pattern counter for checking whether a draft reads like me, with a first measurement |
| `iteration/usage-log.md` | Where I measure whether the routing actually saves tokens |

### The skills

| Group | Skills |
|---|---|
| Research and markets | `research-note`, `markets-note`, `stock-pitch`, `second-order-effects`, `deep-order-effects`, `predictive-history`, `x-explainer-visuals` |
| Testing ideas before risking money | `the-council`, `edge-backtest`, `quant-edge-lab` |
| Recruiting and outreach | `recruiting-pack`, `network-outreach`, `networking-crm`, `my-writing-style`, `humanize` |
| Running the system | `orchestrator`, `prompt-improver`, `model-router` |
| Everything else | `revise-module` (exam revision guides), `blind-analyst` (cold-read review of a website), `small-business-site-build` |

## Recently built

| Build | What it does | Where |
|---|---|---|
| Orchestrator (Dec 2026) | One lead chat runs several worker chats through an append-only board: each worker reports one line, and anything outward-facing stays a draft until I say yes to the exact text. | `skills/orchestrator`, `handoffs/STANDARD.md` |
| Prompt benchmark | A 48-check, 12-category benchmark for long agent prompts. Two fresh graders score a prompt they did not write; the release bar is a 4 or 5 in every category, with at most two rounds. | `skills/prompt-improver` (the benchmark doc itself is private) |
| Gemini bridge (2 Dec 2026) | `gem` calls Gemini headless from the terminal. Claude orchestrates; Gemini does bulk reading and a second-opinion red team. Each job is a packet checked against a written standard, and if Gemini fails, Claude says so and does the job. | `bin/gem`, `handoffs/` |
| Routing refresh (Nov 2026) | Re-based the model table on list prices: Haiku is about 1/20 of Sonnet, Opus 2x, Fable 5x. Haiku takes every mechanical step, Fable is kept for council verdicts and hard theses. | `agents/ROUTING.md`, `skills/model-router` |
| Edge testing | Paper back-tests with pre-registered kill rules and a trial budget, so an idea is killed on numbers set before the test, not after. | `skills/edge-backtest`, `skills/quant-edge-lab` |
| Council | Five advisors, a blind cross-review, then a chairman verdict, run on a decision or thesis before I act on it. | `skills/the-council` |
| Vault graph (11 Dec 2026) | Built a graph of my Obsidian vault with graphify, at no model cost: 6,031 nodes and 8,462 edges. Skills query it before opening three or more notes. | Private vault |
| Humaniser upgrade (14 Dec 2026) | Merged rules from three MIT-licensed open-source rule sets into `humanize`, then measured before and after on five of my own emails and five Claude drafts. Small sample, not a detector. | `skills/humanize`, `tools/humanize-eval/` |

## How it works

One Opus model orchestrates. It plans, makes the judgement calls and writes the final piece in one voice. Mechanical work goes down to cheaper workers: Haiku pulls data, checks every number and summarises PDFs; Sonnet does web research, red-teams the thesis and edits. Max two workers in parallel, no nesting, and each one gets only the task, the file paths and the output format, never the chat history.

The rule I care most about: every market or company number has to come from a tool, a filing or a source I gave it. If it can't, it gets labelled "estimate". Whatever comes out of this ends up in front of an interviewer or a PM, so a made-up multiple is worse than no number.

Context comes from an Obsidian vault I use as a second brain (theses, notes log, firm briefs, morning briefs). Skills read the index first and then only the one or two notes the task needs.

## What I've made with it

- A Strait of Hormuz note (Sep 2026, updated Oct 2026) tracing the crude disruption through freight, diesel cracks and CPI to long-end yields
- A France sovereign-debt note (Oct 2026) on debt-to-GDP, interest costs and the risk OATs reprice from core to semi-core
- A gilts note into the 17 December 2026 MPC (v3) arguing the hikes priced for 2027 lean on an oil shock that has partly reversed
- LSMF stock pitch work off a 135-name real assets screen

The notes are on my LinkedIn.

## Things I've learned building it

- A skill can't change the model it runs on. Routing only happens in two places: the model I pick for the chat, and the model each subagent file pins.
- Subagents aren't free. Each starts cold and re-reads its setup, so a two-line lookup is cheaper done inline. I only delegate work that is mechanical and either bulky or parallel.
- Every skill ends with a "Done when" line. Without it the model keeps going and pads.
- Stable text at the top of a prompt, variable input last, so the prompt cache actually gets hit.

I dictate most of my prompts with Wispr Flow; my rough guess is it saves 20–30 minutes of typing a week (not measured).

## Using it

Each folder in `skills/` installs as a Claude skill; the plugin installs in Claude Code or Cowork from `agents/max-finance-agents/`. `CLAUDE.md` and `AGENTS.md` point Claude Code and other agents at the routing table. Setup for ChatGPT is in `prompts/chatgpt/SETUP.md`.

Max Brenner · [LinkedIn](https://www.linkedin.com/in/maxjbrenner/)
