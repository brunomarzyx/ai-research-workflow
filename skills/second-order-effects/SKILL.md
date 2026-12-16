---
name: "second-order-effects"
description: "Trace a shock (CEO scandal, export ban, outage, policy, price spike, deal) through competitors, suppliers, customers, capital flows and policy to find unpriced 2nd/3rd-order trades. Use for \"second-order\", \"knock-on effects\", \"who else benefits\", \"where does the money go\"."
---

# Second-Order Effects

Goal: find where value *moves* after a shock, rank downstream names by **edge remaining** (relative impact × confidence − already priced), and pin each idea to a falsifier. First-order is consensus by definition. The edge sits in ratio shifts, non-overlapping suppliers, forced actors and channels nobody is modelling.

Lineage (documented calls): Burry (who is forced to act), Soros/Druckenmiller (policy arithmetic, reflexivity), Marks (what is priced), SemiAnalysis/Citrini (binding constraint → non-obvious suppliers), Situational Awareness (compute → GW → deliverer), Mauboussin (price-implied expectations).

## Ground rules
- Every price, multiple, share figure and date comes from a tool, filing or cited source; otherwise "estimate" or "don't know". Never invent tickers or quotes.
- **Source quality:** a load-bearing number needs a primary source (filing, company, exchange) or two independent reputable outlets. Single-aggregator or AI-generated pages (GuruFocus auto-news, FourWeekMBA, crypto/finance content farms) = "unconfirmed". Prediction-market odds are a data point, not a fact.
- **Timestamp every price:** close / after-hours / pre-market on separate lines, never blended.
- Tag every causal link: (D) documented, (H) hypothesis.
- Sceptical default. "No edge — already priced" and "inconclusive" are valid outputs.
- Data order: Financial Datasets → filings → web search (mode "extended" for events under a week old). If a data tool fails, say so in one line and fall back.
- **Depth:** *Quick* (~15 tool calls): Steps 0, 1, top 3 channels, 3-row table. *Full* (~40): everything. Default Quick unless asked.
- Analysis, not advice. No buy/sell instructions in anything public.

## Step 0 — Frame the shock (5 lines)
1. What happened, when, primary sources.
2. Type — pick the dominant one: **demand** (units move) · **pricing-power** (margins move, units don't) · **supply/bottleneck** · **policy/regulatory** · **trust/governance/key-man** · **capital-flow** (holders rotate).
3. Duration: transitory (weeks) / cyclical (quarters) / structural (years) — and what decides which.
4. Physical constraint: can units actually move inside the window? (Booked capacity, contracts, qualification cycles, switching costs.) If not, the near-term effect is price/margin/multiple, not volume.
5. **Attribution:** how much of the subject's drawdown/rally happened *before* the shock? If most of it predates the event, the shock is not the main driver: say so and find the real one.

## Step 1 — What is priced (before any idea)
- Move since the event: the subject, the obvious winner(s), the sector ETF.
- Valuation now vs own 5y average vs index (forward P/E, EV/sales). **Fallback with no financials tool:** price ÷ consensus NTM EPS from a cited article, showing the arithmetic.
- Price-implied expectations: reverse DCF (state discount rate and terminal assumption), or cite a published one and say who ran it.
- **Event straddles a catalyst (earnings, vote, ruling)?** Give the options-implied move if found. Otherwise give a scenario table of price outcomes and let the scenarios carry it.
- Sell-side: target range/dispersion, revisions since the event (confirm each change from two sources).
Output one line: *"Priced: X. Consensus trade: Y (already moved Z%)."*
**If the subject is the shocked company itself,** add a short value range under each scenario (multiple × EPS). Step 2 then maps the third parties.

## Step 2 — Map the chain
| Node | Relation | Exposure (% of its rev/cost) | Shared with rival's chain? | Pricing power | Source |
Cover: direct competitors · tier-1 and tier-2 suppliers (components, materials, equipment, packaging, memory, networking, power) · customers and *their* customers · complements · vendor-financed customers · distributors/ODMs · regulators · index/ETF holders.
**Binding constraint:** name the scarcest input (e.g. CoWoS, HBM, power, licences). Whoever controls it captures the share shift.
**Non-overlapping bill of materials:** suppliers shared by winner and loser get no edge from a share shift. Edge lives only where the chains differ.

## Step 3 — Trace the orders
Write each channel as A → B → C with mechanism and rough size.
- **2nd order:** who gains or loses share, pricing power, volume or cost directly.
- **3rd order:** what those moves force — suppliers' suppliers add capacity, materials, power and labour, customer bargaining power shifts, capital reallocates, policy reacts, feedback loops kick in.
Always check these eight channels:
1. **Ratio/share shift.** If share moves x pts, what is each node's incremental revenue as a % of *its own* revenue? It's small for giants and large for pure plays, so the pure plays are the trade.
2. **Pricing power.** Who now negotiates harder? Margins move before units.
3. **Forced actors.** Who must act regardless of view (covenants, index rules, export licences, capex already committed, margin calls)?
4. **Policy channel.** Does the shock invite rules that hit the whole sector, "winners" included? Does it speed up foreign substitution?
5. **Key-man / relationship channel.** Which deals, allocations, financing or political access depended on one person?
6. **Capital-flow channel.** Index weight, ETF flows, crowded holders, rotation targets, buybacks.
7. **Reflexive loop.** Price → funding → fundamentals → price (e.g. a falling stock makes vendor financing harder, which weakens the customers that relied on it).
8. **Time-to-impact.** Design-win cycles, contract terms, inventory: when can this first show up in reported numbers?

## Step 4 — Score and rank
| Name | Order | Direction | Mechanism (one line) | Relative impact (est.) | Confidence H/M/L | Priced? (move since event, multiple) | Time-to-impact | Edge rank |
Relative impact scale = incremental revenue or EPS as a % of *that node's own*: High >5%, Med 1–5%, Low <1% (estimate; show the arithmetic for the top row). If no figure is obtainable, say "unsized", don't guess.
Edge = big relative impact × high confidence × little price move so far. Prefer **pairs** (long beneficiary / short loser, same factor) to isolate the effect from sector beta, and convex structures where timing is uncertain.

## Step 5 — Kill it
For the top 3 ideas, write the strongest counter-argument, then check them against these failure modes (each has a real precedent):
- **Already priced:** the pop *was* the second-order trade (thematic power baskets published after the move).
- **Right chain, wrong timing:** Burry 2005–07, Chanos on China property, Grantham 2021. Size so that being early is survivable.
- **First-order effect underestimated:** Chanos short Tesla.
- **Shared factor:** several "different" ideas are one beta bet (AI-capex baskets).
- **Shock reverses:** CEO stays, deal resumes, ban is lifted.
- **Policy hits the winner too.**
Every surviving idea needs a dated, observable **falsifier** and a **check-by** date.

## Step 6 — Output (≤ ~900 words unless a full note is asked for; drop any of the eight channels that had no data rather than padding)
1. `Shock:` one line · `Type / duration:` one line
2. `Priced:` one line (Step 1)
3. Top 3 chains: A → B → C, tagged (D)/(H)
4. Ranked table (Step 4), max 5 rows
5. Base-rate box: analogues and outcomes
6. Scenarios with probabilities (judgement, labelled), plus what each means for the top names
7. What would change my mind · watch list with dates
8. One-line reusable framework
9. Sources

## Base rates — founder/iconic-CEO shocks (sourced, thin: directional only)
| Case | Event | Reaction | Later |
|---|---|---|---|
| Apple, 24 Aug 2011 | Jobs resigns, Cook (insider) named | +0.7% close, −5% after hours | +77% by 23 Aug 2012 (Fortune) |
| Apple, Jan 2009 | Jobs medical leave | −10.8% in a week | +60% in ~6m vs Nasdaq +23% (IBTimes) |
| HP, Aug 2010 | Hurd out (conduct) | ~−10% after hours | Hurd went on to Oracle |
| Wynn, Jan 2018 | Founder misconduct report | −11% intraday | — |
| Alibaba, Dec 2020 | Regulator/political vs founder | −13% day, −30% from peak | — |
| McDonald's, Nov 2019 | CEO fired, insider named | −1.9% open | Wendy's +2.2% that day only |
| Intel, Jun 2018 / Boeing, Dec 2019 / Disney, Nov 2022 | CEO change | Rose on the day | — |
Lessons: (1) day-one moves are mostly −3% to −11%; the largest come when the scandal touches the **regulator or the product**, not just the person. (2) A named insider successor on day one cushions it. (3) A moat independent of the founder (Apple, Starbucks) recovers; a person-dependent one doesn't (HP). (4) No sourced case shows the competitor taking **lasting** share — competitor moves were one-day pops. (5) Check valuation going in and customer switching costs.
Compare like with like: the subject's **cumulative move since the event** against the analogues' day-one move and their later path. Verify any analogue you add.
Separating variables: founder-independent moat · named successor · personal vs regulator/product scandal · starting valuation · customer alternatives · board retains vs ousts.

## Fresh-chat prompt (when the skill isn't loaded)
> Act as a sceptical cross-asset analyst. Shock: [EVENT, DATE, LINKS]. Subject: [TICKER]. Run a second- and third-order effects analysis: (0) frame the shock: type, duration, whether units can physically move in the window, how much of the move predates the shock, 3–5 historical analogues; (1) what's already priced: move since event, forward P/E vs 5y average and index, reverse-DCF implied growth, consensus trade; (2) map the value chain with the binding constraint and the non-overlapping bill of materials; (3) trace A→B→C across share shift, pricing power, forced actors, policy, key-man, capital flows, reflexive loops, time-to-impact, tagging each link documented or hypothesis; (4) rank 5 names by relative impact × confidence − already priced, preferring pairs; (5) kill the top 3 against failure modes (already priced, wrong timing, first-order underestimated, shared factor, shock reverses, policy hits winner) and give dated falsifiers; (6) scenarios with probabilities. Every number from a cited source or labelled estimate; load-bearing numbers need a primary source or two independent reputable ones; timestamp prices (close / after-hours / pre-market). ≤900 words + sources.