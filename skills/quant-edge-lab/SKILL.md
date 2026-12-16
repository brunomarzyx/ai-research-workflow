---
name: "quant-edge-lab"
description: "Run a Quant Edge Lab session: bps triage of ideas, pre-registration with bps kill rules, trial budget and DSR count, guarded gate runs, and the session-close checklist."
---

# Quant Edge Lab session skill

Repo: ~/Documents/05 Projects/quant-edge-lab. Playbook: ~/Documents/05 Projects/backtest-playbook (lessons.jsonl).

## 0. Open
1. Read NEXT_SESSION.md, EDGE_LOG.md, TRIALS.csv, lessons.jsonl. Max's decisions in NEXT_SESSION are final; don't re-ask.
2. State: trial rows, DSR count (rows + every grid cell), spend, Databento credit.

## 1. Triage gate (before any card or code) — L028/L030/L035
- Gross bps per trade from the paper (show the arithmetic) / our round-trip cost in bps at the in-sample-median price.
- Costs: MNQ $2.22 RT = 2.04 bps at NQ 5,433.75; MES $3.72 RT = 3.28 bps at ES 2,265.75. Current-price figures are reported beside these, never instead.
- Drop anything under 1.5x on the cheapest-cost contract (MNQ first).
- Hard filters: flat by 16:10 ET, no overnight or weekend holds (PROPFIRMS.md); single-market rules only.
- Check whether the paper's OOS overlaps our holdout (ES/NQ from 2023-07-31, RTY from 2024-12-24) BEFORE reading its results (L036).
- Name who is on the other side and why a large fund leaves it.
- Probe data depth before registering: a trial whose bars or inputs are too short for the kill rule's n is not registered and never enters the DSR count.

## 2. Pre-registration template (EDGE_LOG, committed before any code)
```
## H### — <name> (registered YYYY-MM-DD, commit <hash>)
Source (URL, date opened, pages):
Market / bars / session window (ET):
Rules a stranger could execute (entry, exit, stop, size 1 micro, fill rule):
Parameters: single frozen cell (grid only if Max approved it; every cell adds to the DSR count)
Expected sign and gross bps:
Other side / why not arbitraged:
Costs: $ view (commission + 1 tick/side; 2x) AND bps view fixed at in-sample-median price
Kill (in-sample, bps): n<200 (intraday) or <100 (1h+); gross bps<=0 in either half; net bps<=0; PF(bps)<1.15
Gates 3a-3h with exact pass thresholds and the chosen-point rule
Holdout: path + once-guard
```

## 3. Trial budget
- Every market, timeframe or grid cell counts. DSR uses rows + cells. Exploratory sensitivity runs, placebo patterns and descriptive looks go in a looks register and are counted in the DSR count or shown as a second count beside it.
- Max 5 new trials per idea round unless Max says otherwise.
- Never rescue a near-miss by widening a grid: each cell raises E[max SR] (L034). Prefer a single-cell confirmatory registration or accept the fail.

## 4. Running gates (unattended-safe) — L031/L032/L033
- Walk-forward: qel/walkforward.py make_folds, split by session/calendar blocks.
- Before any run that can reach the holdout, the runner must: (a) reproduce the last logged trial exactly or stop; (b) verify any custom permutation grid reproduces engine gross bps or stop; (c) write a once-guard file when the holdout is scored and refuse if it exists.
- Stop at the first failed gate. Commit the runner before it runs.
- Report all-days Sharpe beside trade-days Sharpe, per-fold OOS, and the best year's share of P&L. Treat OOS efficiency > 1 as non-stationarity.
- Costs always on; 2x stress always run.

## 5. Session close checklist
1. TRIALS.csv row per trial (IS stats, OOS stats, n, verdict, DSR count).
2. EDGE_LOG session lines: what was tested, gate results, holdout status.
3. lessons.jsonl rows for every surprise, with evidence. A lesson seen twice becomes a rule here or a unit test in the repo.
4. NEXT_SESSION.md: status, decisions needed from Max (one line each), next plan, carry-overs.
5. Vault note: ~/Documents/Second Brain/10 Projects/Quant Edge Lab.md (status, next, log line, updated: date).
6. git commit (lessons.jsonl lives outside the repo; not under git).
7. Final message: tested / trial count / gate results / spend / next step. No claim of an edge before every gate passes. £0 spend before gates pass; never place orders, sign up or enter keys.