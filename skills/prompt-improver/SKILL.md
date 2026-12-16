---
name: "prompt-improver"
description: "Build an orchestrator or handoff prompt to the 5-standard first time, then grade it once against Prompt Benchmark v1 and patch gaps; use when writing or fixing any NEXT_SESSION brief, agent prompt or long task prompt."
---

# Prompt improver

Goal: a prompt a fresh agent can run with zero extra context, without inventing results, overspending or stalling. Build it right first (section 0), so the grade (section 1) is a check, not a rebuild.

## 0. Build to the 5-standard before any grading
For an LQDF run prompt, start from the run-prompt template (vault: 10 Projects/LQDF FX & Rates/Deep research/dr1/06-run-prompt-template.md) and state only what differs; the template already holds every item below. For any other prompt, write the first draft with every item below already in it. These are the misses graders caught on past drafts.

Skeleton, in this order: Done means / Terms / Fixed inputs / Steps / Evidence rules / Budgets and limits / Output contract with pre-send check.

1. Done means: one or two lines at the top. A null result counts as success. Say every section is written either way.
2. Terms block: define every verdict word, label and role the prompt uses (e.g. "subagent", "not verified", "usable URL", "hard blocker", "the bar"). If a word decides an outcome, it has a definition.
3. Fixed inputs: the user's facts written into the prompt as numbers (hours, cash cap, skills, dates). No reference to a doc, vault note or earlier chat the fresh agent cannot see. Examples the user gave for context are labelled "context only, not candidates".
4. Steps numbered in run order. Each step names its input, its output and what to do if it fails. Nothing is decided in a step before the data for it exists.
5. Every threshold is a number. Every scoring scale has anchors for 1, 3 and 5 and states its direction (which end is good).
6. Decision ladders are ordered and "first match wins". No two rules may fire on the same item without the order settling it.
7. Tie-breaks and empty sets: say what happens on a tie, on zero survivors, and on fewer than N.
8. Every branch or track has a path to every outcome. Check that no rule makes a whole class of item unable to reach the top verdict by accident.
9. One budget per resource (searches, money, tool calls), split per actor, with the tally format ("Searches: n/25"), who counts the subagents' use, what happens on an overrun, and a hard stop that says "finish from what you have".
10. Subagent contract for each worker: exactly what it is given, what it is not shown, its allowance, its return schema, a word cap, and a self-reported count line. Cap on workers, no nesting, only the orchestrator writes the final piece.
11. Fallbacks never block: every probe, worker or tool failure has a labelled non-blocking fallback. "Stop and ask" only for irreversible or paid actions.
12. Human handback: a named "Flags for <user>" section in the output for doubts and approvals, never a mid-run question. At most one clarifying question, before step 1.
13. Evidence rules: raw evidence required (URL from this session, command output), or the words "estimate" or "not found". Single-source claims are marked.
14. Output contract: section order, table columns, word caps, and what to write when a section is empty. Do the arithmetic: add up the required contents and check they fit under the cap, then give the trim order.
15. Pre-send check: one line listing every count the output must satisfy, mirroring the requirements above (rows, scores per row, verdict consistency, word caps, budget).
16. Self-trace before grading: walk three edge cases through the draft yourself (two rules conflict on one item; a worker returns half its rows; the top pick is blocked late). Fix anything where two agents could act differently.
17. Budget arithmetic: count the orchestrator's own writes (each progress append, each deliverable, skill loads, the worst-case fix path) before setting its cap, and size the close-out reserve to that path. Seven deliverables needed 80 calls with a stop at 60, not 60 with a stop at 45.
18. A verifier's sample must fit its call cap (one re-open per call). In a backtest run, scope the verifier to summary sentences against every window and to the engine against the pre-registration; the adversarial pass is a red-team of the pre-registration before scoring. Say what row is written for a sampled item it never reached, and what happens to a top-verdict item left unverified.
19. Any "already done / already tested / duplicate" key needs enough fields to tell variants apart (add a signal or variant label). When workers score their own items, the top verdict needs a floor on the evidence factor, not only a sum.
20. Anything in Fixed inputs that workers need (search seeds, paths, lists) is named in the worker contract. If the orchestrator is told to keep context lean but must write from worker rows, give it a digest file to read once.
21. A rule that strikes or removes evidence says how the affected item is re-scored, where the changed status is written when the file is already hashed, and what happens to an item left with no support.
22. Second-hand numbers and abstract-only sources get a grading rule. A resume rule defines what a "finished" worker folder is.
23. A fitted model states its exact objective (sum or mean loss, penalty factor, penalised terms, sd convention, solver steps). A fix-and-rescore path names the new file, the output folder and which folder is final.
24. A "nothing qualifies" path lists which Done files exist, which are header-only, and whether the dashboard or report is still built. A call-cap rule hit during a background job says it wins over "finish the current step" and caps the polls.
25. Backtest data: a holdout rule says which scripts may read timestamps past it and what happens to a trade open at the holdout date; signals on back-adjusted series use returns, never levels; a market held in two datasets names the file and cost used.
26. Baselines and noise checks: say how baselines handle rules whose direction varies; define "halves" by trades; a bootstrap noise floor keeps the original date index and per-bar OHLC ratios, and units under the trade minimum get NA.
27. Resume and hand-back state: resume reads the newest run folder's progress.md (runs/*/), carries the call count forward, and Flags for the user live in a file (flags.md) that the final message copies, never only in chat.
28. Long background jobs on the Mac: atomic chunk files (.tmp then rename, sha256 logged), a pgrep check before relaunch, cumulative compute minutes, caffeinate -i, a no-progress kill rule. macOS has no `timeout` command.
29. Event studies: anchor every window (e.g. Monday 00:00 UTC on or before the event), half-open intervals, exclude the event week, an NA floor on items, and a rule for overlapping events of one entity.
30. Classifier gates: a fallback model with fewer classes gets its own outcome (it cannot PASS) and its effect on every downstream index is stated; two-labeller gold needs a kappa floor, a minimum per-class count for macro-F1, and a note that consensus gold flatters the model.
31. Gemini (gem) inputs stay under about 1,500 words; a ~4,000-word red-team timed out at 5 minutes.
32. Freezes: a freeze writes a named file and logs its sha256 on the FREEZE line itself. Later red-team fixes go to a -v2 file, never into the hashed one. A resume that finds a FREEZE with no downstream rows reuses the frozen file unchanged.
33. Fallback environments: if a fallback skips a step (no Mac, no vault), set every score factor that depended on that step to a stated value and say whether the top verdict is still reachable.
34. Ids and schemas: any id used as a tie-breaker has a construction rule. Every CSV in the output contract has columns, and a worker's row schema carries every field a scripted factor reads. A factor case between two anchors takes the lower.
35. Worker timing: state one timeout for every worker, verifier and red-team, define a short return by row count, and say what happens to a row with no supporting finding. The call-cap rule says whether a running worker is collected or abandoned.
37. Partial tool loss: when a tool is down, the fields it would fill say `blocked: <tool>`, never `not found`, 0 or "none" — a blocked check must not reach the reader as a null result. Name per step what still runs. A partial worker return (timeout) keeps its rows; "short return" is measured against the full item count.
38. Draft-only and fact rules: if outputs are draft-only, allow editing the run's own draft (e.g. `update_draft`) so the pre-send check can fix length without a second draft. A fact hierarchy says what happens when a source contradicts itself or a later source, what confirms a fact (only sources the subject controls, never our own drafts), and that a newer message from the subject overrides Fixed inputs everywhere. Entity matching (profiles, listings) has a rule for two matches; relative date labels ("1w") fall to the stricter bucket.
39. Every word cap is checked against its required items, with a trim order that never cuts the items the reader must answer. Say which prompt wins over standing Project instructions.
40. Prompts covering more than one run folder: say which steps belong to which run, which progress file each step appends to, and keep one call counter per session in one named file. Progress appends ride in the same call as the step's last script.
41. Sample sizes and baselines: the n behind any threshold counts valid outcomes only (has a bar, a non-zero direction, a non-NA horizon), never dated events. A baseline rate is computed over the unit's own event span, with the treatment of bars near the cut-off stated, and a both-halves test names the baseline each half is compared with. Check event files for blank dates before writing the prompt.
42. Verifier disagreements: say who is presumed right, how many calls the diagnosis may take, whether an engine fault rescores every unit to -v2 files, and that this is the one exception to "found, not fixed". A verifier that sees no results cannot choose its own sample by result size: the orchestrator names the units, with a tie rule, and the verifier returns the baseline as well as the counts.
43. Call-cap and close-out: units left unscored at the cap still get a results row, and the trial count is taken on registration whether or not scored. Close-out writes outside the run folder are logged and not retried, so they cannot block the completion line.
36. Research-then-pre-register prompts: stops, targets and time stops come from a stated default source, not from inspecting prices; pre-registration fields include stop versus target in one bar, gap fills, the driver flipping during a hold, bar session and the random seed. A "frozen folders unchanged" check needs a baseline listing taken at step 0.

## 1. Independent grade (never self-grade)
Grade against the project doc "Prompt Benchmark v1" (48 yes/no checks in 12 categories, built from Anthropic and OpenAI prompting guidance, with a backtest supplement). Save the prompt, the benchmark and the source brief as local files in the workspace and spawn TWO fresh graders in parallel (Opus, per Max's 15 Dec 2026 routing; Fable only if he asks) that have NOT seen how the prompt was written and use only the Read tool. Give each a council seat as well as the benchmark: one operations and token sceptic (budgets, stalls, thin output, unserved parts of the brief), one domain sceptic (will the output be usable, can the scoring be gamed). Give each: the benchmark path, the prompt path, the source brief (if any), and two or three concrete edge-case scenarios to trace through the prompt (different scenarios per grader). Tell each grader: "A 5 means no defect that would make two competent agents produce materially different or unusable results; do not withhold a 5 for style or for edge cases a competent agent would resolve the same way. For every category below 5, return the exact old text and new text that earns the 5." A check passes only if both graders pass it.

Release bar: every category 4 or 5, and no fail in the domain category. Target: all 5s on the first grade if section 0 was followed.

Rounds: at most two. Round 1 grades the section-0 draft. Apply the fixes as patches. Run round 2 only if any category was 3 or lower, or the user asked for all 5s. After round 2, apply the remaining fixes and stop: fresh graders find new small points every round, so do not chase them with a third round unless a category is still under 4. Report honestly which fixes were applied after the last grade and so are ungraded.

If the benchmark doc is missing, fall back to the legacy rubric below (1–5 with one-line evidence):
1. Goal clarity: is there an explicit "done means" success condition, and does a null result count as success?
2. Self-sufficiency: list every undefined term, model name, acronym, script, path and doc reference.
3. Constraints/safety: budgets (money, credits, API calls) with a running tally and hard stop; irreversible actions; branches never to touch; what goes back to the human.
4. Ordering/gates: dependencies explicit; a fallback for EVERY probe or step failure.
5. Acceptance checks: every step verifiable by a command or count, not "looks done".
6. Delegation: worker count cap, file/dir ownership per worker, branch isolation, who edits shared docs, output format.
7. Anti-hallucination: raw evidence required (HTTP status + snippet, command output); explicit verdict vocab (edge / no edge / underpowered / not run).
8. Concision: redundancy and padding.
9. Output contract: exact paths, table columns, file schemas, final handoff block.
The reviewer returns at most 10 issues, most severe first, each as exact old → new replacement text, ≤500 words total.

## 1b. When prose keeps failing determinism
If a rule set fails the "two agents would get the same result" check twice, stop editing the wording. Write a reference implementation (standard library only) with a built-in --selftest, test it on hand-built scenarios plus a randomised invariant check, put it where the run will happen (confirm by sha256 and by running the self-test there), and make the code the definition. Keep a short plain-English summary in the prompt and say the code wins if they differ.

## 2. Apply with judgement
- Check each fix against facts the reviewer can't see (real repo names, paths, the user's standing rules). Reject or correct wrong fixes; e.g. a reviewer may guess the wrong repo.
- Prefer non-blocking fallbacks over "stop and ask" unless the action is irreversible or costs money.
- Apply as Edit calls; don't rewrite the whole prompt. A full rewrite is allowed only once, and only if the draft skipped section 0.
- A fix that adds a rule must not break another: after patching, re-run the section 0 self-trace (item 16) on the changed lines.

## 3. Standard inserts (add if missing)
- `Done means:` one or two lines at the top.
- Definitions line pointing to where models/tests are defined.
- Budget: test call first → running CSV → hard stop below the cap → write partial and finish.
- Probe evidence: raw status + snippet in the log.
- Lessons/ledger: read last lines, match schema, append only.
- Open flags from the previous run, each with a disposition.
- Tool-call budget per unit of work with a stop point at 80%, and a never-overwrite rule for existing files.
- Worker ownership: one scratch folder per worker, a fixed return schema, and only the orchestrator edits shared docs.
- Verdict words defined numerically (e.g. edge needs at least 20 trades and a beat of both baselines).

## 3b. Extra checks for backtest or data-collection prompts
Ask the reviewer for these by name, and put them in the first draft:
- Release times: for every data source, when is it published relative to the signal time and the price used? (A Friday close precedes the Friday COT release; FRED daily values post the next business day.) Event calendars carry a scheduled flag and a confirmed clock time per row.
- Filters such as seasonality use only data before the signal date.
- Indicator rules are binary, numeric and frozen before any history is collected.
- Trade rules leave no room for two agents to get different P&L: entry window, ATR window, stop versus exit on the same day, re-entry, non-trading-day exits, contract rolls.
- Bulk history files and one script instead of page-by-page fetches, with a row-count check.
- Free-plan limits of every named tool, with a fallback source.

## 3c. Extra checks for idea-screen or research prompts
- Scores: six or fewer factors, each with 1/3/5 anchors; verdict bands numeric.
- Kill rules that depend on found data (an incumbent's price) say what happens when the data is "not found".
- Items needing sensitive data (footage of minors, patients, care residents) are capped below the top verdict and flagged, not silently scored.
- Tracks without a customer get their own wording for customer, price and first-result checks.

## 4. Finish
Save the improved prompt to the project (claude/<NAME>.md), then reply with: a score summary (before → after where it changed), the fixes applied, any reviewer fixes rejected and why, which fixes are ungraded, and the one-line paste instruction (which model, fresh chat).

## 5. Log the run
Append to the project's prompt-and-skill-building memory note: what the reviewer caught that the draft should have had, what was rejected, and any time sink. Then, in the same turn, propose an edit to this skill that adds every miss section 0 does not already cover. Project memory is only readable inside that project; this skill is the store that follows Max into every chat and project, so a lesson is not saved until it is in the skill.