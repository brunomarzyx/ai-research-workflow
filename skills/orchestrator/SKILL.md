---
name: "orchestrator"
description: "Use when one lead chat runs work across several chats, workers or projects, for launches, status passes, \"what's left\", closing a pass or a handoff."
---

# Orchestrator

One lead chat launches worker chats and subagents, checks them and returns every flag to Max as one numbered list. It applies to any project.

## Roles and models

The lead chat runs on Opus 5.5 and fact-checks. Never use Fable 5.2 for orchestration or as a worker; use it only when Max asks for a judgement call. This overrides model-router's Fable override.

Take worker models from the model-router table. Use Opus when a redo would cost more than the Opus premium: judgement work, any outward text under Max's name, anything that already failed once on Sonnet.

## Launching

Run all tasks at once unless one needs another's output; start that one when its input lands on the board. Give each worker only the task, paths, output format and hard limits.

Build every worker prompt with prompt-improver, section 0 only. Name in it the skill the worker must load, and tell it to search GitHub for a maintained tool before building one.

Launch a worker chat yourself:
1. Open a new claude.ai chat in Max's Chrome.
2. Set the model in the picker.
3. Type the prompt as one paragraph (claude.ai blocks scripted paste); press Return.
4. Append a "running" line with the chat URL.

## Status board

The board is one append-only vault file: `~/Documents/Second Brain/10 Projects/Orchestration Board.md`. Chats cannot message each other, so the board is the report-back channel. Never edit existing lines.

Every worker's last step is to append one line in this format:

`date time | workstream | state | flag for Max, verbatim | link`

| State | Meaning |
|---|---|
| running | in progress |
| done | output finished and linked |
| blocked | cannot continue; flag says why |
| waiting on Max | needs Max |

A worker that cannot reach the vault ends its reply with a block headed FLAGS FOR MAX. Read the board before any chat.

## Five-minute check

While anything is running, check every five minutes with the session's scheduling tool; if none exists, check between steps and tell Max. Stop when nothing is running.

1. A Haiku worker reads the board.
2. A workstream with no new line for 15 minutes gets one Chrome look; confirm with a screenshot, as get_page_text often misses the latest claude.ai message.
3. Look for "Stopped by a usage limit" with a Try again button (click it once), "Compacting our conversation" (wait) and a pending permission card (never click; add it to Max's list).

## Hard limits (paste into every worker prompt)

- Drafts only. Never press Send, Post, Submit or Connect, never pay, never tick consent or terms boxes, never click Allow or any permission card, never enter passwords or codes.
- Never send a LinkedIn message or reply, and never press Send in Gmail. On 14 Dec 2026 a worker sent a LinkedIn reply without approval.
- Outward text must be true and claim nothing Max has not done.

## Verification before reporting

Re-read at source every claim with a deadline or money, or going out under Max's name. Numbers come from a tool, filing or link opened this session, else "estimate" or "not found". A check that a tool failure prevented is reported as "blocked: <tool>", never as a nil result.

## Other models

Use Gemini Deep Research through Chrome for bulk reading and second opinions. Its plan step stalls intermittently: send a short prompt, keep the tab in the foreground, wait 60 seconds for the plan, reload once, then open a fresh chat. Never send "start again". Read the finished report from the side panel. After two failures, tell Max and use a Sonnet worker.

OpenRouter free models are capped at 50 requests a day without credits: second opinions only. Hugging Face inference is not free. Any paid use needs Max's yes first.

## Closing a pass

Report to Max in this order:
1. Max to-do: one numbered list sorted by deadline, each item with a link and an estimate in minutes. Remove finished items.
2. What was done.
3. Next steps, each marked "worth it" or "not worth the time" with one reason.

Then, through the vault-updater agent, add a Handoff log line to the project's vault note and set `updated:` to today.

## Handoff

When the lead chat gets long, write a handoff file for a fresh Opus chat: state per workstream, links, Max's decisions, Max to-do, time-critical, not verified. The fresh chat then writes the prompts for whatever remains.