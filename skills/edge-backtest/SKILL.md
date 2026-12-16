---
name: "edge-backtest"
description: "Back-test or kill-test a trading or prediction-market edge on paper: triage ideas, pre-register, score honestly, gate, and log lessons. Use for any rules-based backtest or signal test."
---

# Edge backtest

**Done when:** the Step 8 verdict table has a row per idea with n and reason, the pre-registration is committed before the first score, and lessons.jsonl has the new rows.

Nothing leaves the session: no messages, posts, accounts, passwords or payments. Never overwrite an output; save a new one with a -v2 suffix. Edit only `backtest-playbook/` and `_scratch/`.

Paper only unless Max says otherwise. Label every call "paper, not investment advice". Never invent numbers, prices, contract terms, formulas or URLs; missing = "no data". Vendor data never goes in a public repo.

Evidence base (read the relevant file before quoting a number): `~/Documents/05 Projects/backtest-playbook/` → `research/A-validation.md` (validation and scoring), `research/B-edges.md` (where edges exist), `research/C-speed-and-rules.md` (process, power, costs, discretionary rules), `lessons.jsonl` (what worked and what didn't, with evidence). If the Mac isn't reachable, use this file alone and say so.

## Orchestration
- Models follow ROUTING.md and Max's standing preference (Fable for orchestrator and workers unless he says otherwise).
- Log the model each run actually used in progress.md.
- Max 2 workers in parallel. Each gets the task, exact files, acceptance check and output format; returns ≤500 words; bulky output goes to `_scratch/`. When two workers share a data file, fix its schema in both briefs.
- Each worker is capped at 25 tool calls. Under about 5 calls, work directly, and do fixed-step work (engine, scoring, close-out) directly whatever its length; workers are for parallel web reading or bulky output. Only the orchestrator edits shared files.
- Append one line to `_scratch/<run>/progress.md` after each step (step, files saved, models-tried count). If it exists at the start, resume from the first unfinished step.
- Plan ≤8 lines before each phase. Run tests yourself. Commit code and hashes, never vendor data.

## Step 1: triage ideas fast (before building anything)
Score each idea on: documented evidence (B-edges.md), whether Max can lawfully trade it from the UK, data cost, settlement clarity, and the cheapest kill-test. Rank, then run kill-tests in order. Most ideas should die here.

Known edge types, ranked for a UK student who mostly paper trades (detail and sources in B-edges.md):
1. Mechanical drift in short-dated daily-index contracts. Kill-test: trailing 7/30-day change vs next 1–8 weeks, out of sample.
2. Resolution-rule / data-vintage mismatch. Kill-test: 20 settled contracts, settlement value vs the number people watch.
3. Longshot fade (<10c), clustered by event. Evidence is mixed and the bias weakened in 2025; net of fees and spread or it doesn't count.
4. Maker-side quoting. Simulate fills from logged books with adverse selection.
5. Multi-outcome books not summing to 1, net of fees, executable size only.
6. Data-print strikes vs public nowcasts (e.g. Cleveland Fed CPI nowcast) plus the nowcast's error distribution.
7. Long-dated drift toward 50%, against a 10–15% discount hurdle.
8. Extremised small ensemble (nowcast + consensus + own model), judged on out-of-sample Brier.

Cheap kill-tests for any rule (C-speed-and-rules.md): costs-included conditional mean; sign holds in both halves of the sample; survives 2× costs; survives a one-parameter nudge.

## Step 2: settle the contract
Exact resolution source and timestamp, confirmed in writing where possible; revisions policy; UK access and legality per venue; data licence; live fees, spread and depth from the book, not the docs. Source every index mechanic (trims, smoothing, clips) from vendor docs before encoding it. If the settlement series is unconfirmed, every downstream result is provisional; say so on every output.

## Step 3: pre-register (date-stamped, committed before any fit or score)
- Model(s), inputs, horizons, fixed choices, scoring metric, pass bar, tie-break (lowest-numbered passing model wins).
- Required sample, fixed in advance; don't stop early because it looks good.
  - Per-trade P&L, with s = mean/sd per trade: n ≈ ((z_α + z_β)/s)². One-sided 5%, 80% power, s = 0.2 → ~155 trades. This is a derived rule, not sourced; (z_α/s)² alone (~68 trades at s = 0.2) gives only 50% power.
  - Sharpe-based: Minimum Track Record Length (Bailey & López de Prado 2012). Formula as printed is in C-speed-and-rules.md.
  - Brier: no closed-form power found; simulate by bootstrapping per-event score differences.
- Running models-tried count. Report it next to every result. Once a holdout has been scored ~5 times, stop registering models on it.
- Open flags: list the previous run's open flags and unfixed verifier notes, with a disposition for each (fixed, carried, not applicable).

## Step 4: score honestly
- Every input figure carries a source link and the value as displayed. A second worker re-reads it from the link alone, then it is marked VERIFIED, NOT VERIFIED or CONFLICT (both values kept).
- Name the price series. A continuous front-month series carries roll gaps and thin spot months, so show the result on one real contract beside it before reading it (LQDF Round 1: natural gas went from +$6,313 to -$2,635).
- Unit = independent event (contract × settle date), not rows. Bootstrap by event or block (Politis–White block length); use HAC/Newey-West errors and N_eff when forecasts overlap.
- Probabilities: Brier with Murphy decomposition, reliability slope, log score; CRPS for range/bucket grids. Always benchmark against the market mid, the base rate and a naive model, and report the difference with a CI.
- Model comparison: Diebold–Mariano with the Harvey–Leybourne–Newbold small-sample fix.
- Many variants: deflated Sharpe; PBO/CSCV only with a large grid; Reality Check/SPA only with plenty of data. Harvey–Liu–Zhu: treat t < 3 as unproven when many ideas were tried.
- Time splits: walk-forward; purge and embargo when labels overlap. Macro prints: use real-time vintages (ALFRED), never revised data. Event calendars: every row carries a scheduled flag and a confirmed clock time; score scheduled rows only.
- Execution: enter at the ask (or depth-weighted fill), mark at mid, include fees; stress costs at 2×. Use Max's own fills for cost models where they exist.
- Unseen window: before any search on a market, reserve one window, write its dates in the pre-registration and never score a search on it. PROMISING also needs the in-sample floor set in the ladder and a mean R of zero or more on the reserved window, scored once. A hold-out adds to the trial-count correction; it never replaces it (lesson L088: a Gilt range-fade passed 2019–26 and lost on the unscored 2000–04 window).
- Filters and overlays: judge each against random skipping of the same share of signals (200 seeded draws, fixed draw order) in both IS and OOS; a filter that beats it in one window only is fitted (lesson L089).
- Input probe: before registering trials, probe every input for history depth, a bulk-download route, the contract spec and release timing. A trial whose input fails the probe is not registered and never enters N (lesson L090).
- Passive benchmark: score the always-long or always-short position on the same bars, and a drift control, beside every rule. A rule that does not beat the same-direction passive position cannot be PROMISING.

- Evidence horizon: when ranking ideas on published evidence, count a source only if it tests the driver at the rule's own holding horizon in the same asset class. A release-day or intraday reaction is not support for a multi-week rule (lesson L091: six pairings tied at the pass mark on 15-minute evidence until this test was applied).
- Trigger make-up: after freezing a rule with more than one entry condition, run a count-only breakdown of which condition made each trigger, before any score. If one condition makes most of them, flag it and decide before scoring (lesson L092: whole-point round numbers made 198 of 369 fills in a DX level rule).
- Key-source re-read: the one paper a result rests on is re-read by a second worker for sign and predictor construction, not only the headline number (lesson L093).

- Evidence horizon: when ranking ideas on published evidence, count a source only if it tests the driver at the rule's own holding horizon in the same asset class. A release-day or intraday reaction is not support for a multi-week rule (lesson L091).
- Count-only checks after the freeze and before any score, none of which needs a return: which entry condition made each trigger (L092: round numbers made 198 of 369 fills); how many bars trades last and how they exit (L094: a 5-day stop turned a months-horizon macro rule into a 3-bar trade); the spread of stop distances.
- Construction first: run the random-entry baseline on the stop, target and cost construction before judging any signal. If random entries lose, fix or drop the construction; no signal will rescue it (L095: random entries lost 0.19R to 0.29R a trade).
- Minimum stop distance: any stop taken from recent extremes carries a floor in the pre-registration (for example a fraction of ATR), or R per trade blows up when a fill lands next to the stop (L096: one +25.4R trade).
- Key-source re-read: the one paper a result rests on is re-read by a second worker for sign and predictor construction, not only the headline number (L093).

## Step 5: gate
No stake (paper or real) until the decision model passes the pre-set calibration bar in enough segments. A big first-run disagreement with the market is more likely model error than edge: gate first, investigate second.

## Step 6: proxy back-tests (sparingly)
Only if the proxy is built like the settlement series (input data, trim, smoothing, cadence), checked segment by segment. Lesson L004: a monthly-ZHVI fix for a daily index cost a session and moved nothing.

## Step 7: forward record
Log every model's probability daily (decision model + shadows), hash-chained, before outcomes are known. Guard shadow code so it can never break the decision path. Score as settlements arrive. Forward evidence outranks any back-test. Pre-register the forward test itself: review points by trade count, the fields logged per trade and the retirement rule; take no keep-or-stop decision between review points. One logger script serves every live and shadow rule and checks that the newest row is current; a run that only ended cleanly is not a logged day. Verdict stays "inconclusive" below the pre-set n.

## Discretionary setups (indices, crude, FX)
- Write entry, exit, stop and size so a stranger could execute them, before looking at results.
- Journal every live trade at entry: setup tag, stated probability, "would the rule take it?" flag. That journal becomes the dataset.
- Futures: continuous-contract roll method stated; session times explicit; bid/ask, not mid, for fills.
- Monte Carlo / bootstrap the trade sequence for drawdown and streak risk.

## Step 8: verdict and lessons
Verdict table: Pass / Fail / Inconclusive / Not tradeable / Not modelled, with reason and n. Rules-based futures research uses one fixed ladder in every run: NO EDGE, UNDERPOWERED, PROMISING, STRONG, each defined numerically once in the pre-registration template. A run prompt may add labels; it never redefines these four. Only a forward pass at the pre-set n opens a real-money discussion, and that call is Max's.
Then append to `lessons.jsonl` (schema in README.md): one row per lesson, rated most_useful / useful / least_useful, with evidence and source. List which earlier lessons this session confirmed or contradicted. The append happens even when the run's own prompt freezes every other folder: lessons.jsonl is append-only and is the one permitted write outside the run folder. If a lesson changes how a step here should be run, propose an edit to this skill in the same turn, so it applies in every project and not only where it was learnt.
Before finishing, confirm the tests pass, the pre-registration commit precedes the first score, costs were stressed at 2×, and the table has no blank cells.
Final message, in order: verdict table, n, models-tried count, lessons confirmed or contradicted, what is still NOT VERIFIED, file paths.

## Known gaps (verify before relying on)
Unsourced: typical ES/CL/FX cost levels; closed-form DM power; Kalshi vs Cleveland nowcast efficiency; housing-index contract efficiency; UK legal access to US venues. Some formulas were extracted from PDFs and flagged as possibly garbled (Harvey–Liu, Lo): check the originals before citing.