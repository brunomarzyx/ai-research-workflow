---
name: "deep-order-effects"
description: "Trace a market thesis or shock past the third order (4th to 10th+) to find niche, under-followed equities, commodities, FX, rates or credit, with a confidence floor, convergence nodes and falsifiers. Use for \"go deeper\", \"rabbit hole\", \"deep order effects\", \"what's further down the chain\"."
---

# Deep-Order Effects

Start the reply with `Using: deep-order-effects`.

**Outcome:** the few endpoints far down a causal chain where a thesis Max already holds still has edge because nobody followed it that far. Most chains die by order 5. That is a valid result: say where each died and why.

**Done means:** every chain is either stopped with a stated reason or ends in a scored endpoint with a falsifier; convergence nodes are listed; the graveyard is written; numbers are sourced or labelled.

Run `second-order-effects` Steps 0 and 1 first (frame the shock, what is priced). This skill starts where that one stops.

## Terms
- **Seed:** one thesis written as a shock: what moves, which way, how much, for how long.
- **Link:** one causal step A -> B. Every link carries p (chance it holds, 0 to 1), lag (months), pass-through (share of the effect that reaches B) and a tag: (D) documented with a source from this run, or (H) hypothesis.
- **Order:** number of links from the seed.
- **Chain confidence C:** product of p along the chain.
- **Convergence node:** an endpoint reached by two or more chains that share no link after order 1.
- **Neglect:** how little the market connects the endpoint to the seed.

## Link types and default p (override only with evidence, and say why)
| Type | Example | Default p |
|---|---|---|
| Physical or arithmetic | input cost, by-product, capacity, tonnes | 0.90 |
| Contractual or regulatory | pass-through clause, covenant, index rule, tariff | 0.80 |
| Financial | refinancing cost, margin call, capex cut | 0.65 |
| Behavioural | buyers delay, investors rotate | 0.50 |
| Political | policy response, subsidy, ban | 0.35 |

Physical and contractual links are what let a chain run deep. Two behavioural or political links in a row usually end it.

## Steps
1. **Seed.** One line per thesis, with the number that anchors it and its source. Maximum 3 seeds a run (Quick: 1).
2. **Expand through nine doors** at every node: inputs; by-products; substitutes; complements; customers; suppliers' suppliers; financiers; labour and capacity; regulators and tax. Write candidate links, tag type, p, lag, pass-through.
3. **Follow the constraint, not the volume.** At each node ask who holds the scarce thing (capacity, permit, licence, skilled labour, a by-product). The next link goes through them.
4. **Beam.** Keep the 3 best branches per node by p x pass-through x neglect. Cap 40 nodes a seed.
5. **Stop a chain** at the first of: C below 0.15; effect below 1% of the endpoint's revenue or cost ("unsized" if no figure, and it cannot rank above Watch); lag beyond 24 months; three (H) links in a row; the endpoint already moved in the expected direction by more than its sector since the seed. A chain made only of physical and contractual links may continue to C of 0.10. Record the stop reason.
6. **Check each surviving link** with one search: is it documented? Upgrade to (D) with the source or leave (H). Never upgrade from memory.
7. **Convergence.** Where independent chains meet, combined confidence = 1 - product of (1 - C). These rank first.
8. **Score endpoints** 1, 3 or 5 on each (5 is best):
   - Confidence: C below 0.2 = 1; 0.2 to 0.4 = 3; above 0.4 = 5 (use combined C for convergence nodes).
   - Size: under 1% of revenue or cost = 1; 1 to 5% = 3; over 5% = 5.
   - Neglect: seed and endpoint appear together in mainstream coverage = 1; in trade press only = 3; no coverage found linking them = 5.
   - Unpriced: endpoint moved with the thesis more than sector = 1; in line = 3; flat or against = 5.
   - Tradable: not accessible = 1; listed but illiquid or foreign-only = 3; liquid and reachable from a UK retail account = 5.
   Total out of 25. **Act-on research:** 19+. **Watch:** 13 to 18. **Drop:** 12 or less. Ties: higher Confidence wins, then higher Neglect.
9. **Kill the top 3.** For each: the strongest reason the chain breaks; what else must be true; does it die if the seed reverses; is it the same factor as another idea. Give a dated falsifier and a check-by date.

## Evidence rules
Every price, figure and date from a tool or a source opened in this run, else "estimate" or "not found". A load-bearing number needs a primary source or two independent ones. Timestamp prices. Own arithmetic is marked "my calc". Analysis, not advice; nothing about Max's positions.

## Budgets
Quick (default): 1 seed, about 20 tool calls, up to 8 orders. Full: 3 seeds, about 60 calls, max 2 workers (each gets one seed, the link table format and a 16-call cap; no nesting). At 80% of the budget stop expanding and finish Steps 7 to 9 from what exists. Financial Datasets first for US names; if out of credit say so once and use web search.

## Output (about 900 words; Full: 1,500)
1. `Seed:` one line each. `Priced:` one line.
2. Chain map: each chain as A -> B -> C..., every link tagged (type, p, D or H), with C at the end.
3. Endpoint table: name | asset | order | chains reaching it | C | score /25 | band | falsifier and date.
4. Convergence nodes, one line each on why the chains are independent.
5. Graveyard: chains that stopped, the order they reached and the stop reason.
6. Feedback loops found (an effect that feeds back into the seed).
7. Flags for Max: unsourced links that carry weight, untradable ideas, anything overlapping an existing thesis.
8. Sources.
Pre-send check: every chain has a C or a stop reason; every endpoint has five scores and a falsifier; no (H) link is described as fact; budget line present ("Tool calls: n/20").

## Save
In the Markets research project: append endpoints scoring 13+ to the thesis ledger as "deep-order candidate" under the parent thesis, with date and falsifier. Never rewrite an existing thesis.