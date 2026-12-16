---
from: Claude
to: Gemini
status: open
created: YYYY-MM-DD
---
# Handoff: <slug>

One file per job, named `YYYY-MM-DD-<slug>.md`, kept in `ai-research-workflow/handoffs/`.
Claude writes everything above `## Result`. Gemini appends under `## Result` only and changes nothing above it.

## Task
<one sentence: what to produce>

## Inputs (by path, from the vault root)
- <path>

## Output format
<table | bullets | ≤N words>. British spelling, conclusions first, no preamble.

## Done when
<the condition that means stop>

## Budget
Model: <default | gemini-4-neon-high | gemini-4-carbon-high>. Time limit: <e.g. 300s>. No paid API calls.

## Verification (Claude does this after)
- `git diff` on this file shows additions only, all below `## Result`.
- <the check that proves the result is right: a number against its source, a quote against the note>

## Rules
- Append only. Never delete or rewrite any line in this file or any other note.
- Touch no file other than this one unless Inputs says so.
- Every market or company number carries a dated source, or is labelled "estimate".
- If an input is missing or you cannot do the job, write `BLOCKED: <reason>` under Result and stop.

## Result
