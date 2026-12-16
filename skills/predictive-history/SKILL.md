---
name: "predictive-history"
description: "Jiang Xueqin's (Predictive History) view on an event, country, commodity or equity, how it shifted, his current read, then the strongest counter."
---

# Predictive History: Jiang's lens + counter

Goal: show Max how Jiang reasons about X, so he finds angles he would not otherwise consider, then show where that reasoning breaks. A good answer is specific (dated, sourced), sounds like his logic rather than his catchphrases, and always ends with a hard counter.

Trigger: Max names Jiang, Professor Jiang or Predictive History, asks for "his view" or a "Jiang lens" on an event or asset, or wants a current-view briefing. Example triggers include "Jiang's view on oil", "what would Predictive History say about the Fed" and "run the Jiang lens on copper". Not for questions that mention neither Jiang nor Predictive History.

## Sources (load only what the question needs)

This Claude install is SKILL.md only. The full cards live on Max's Mac; read them with Desktop Commander:
1. `~/.codex/skills/predictive-history/references/topic_views_geo.md`: 8 cards (US/Trump, Iran & Gulf, Israel, China/Taiwan, Russia/Ukraine, Europe, East Asia, Americas).
2. `~/.codex/skills/predictive-history/references/topic_views_markets.md`: 8 asset cards and 6 theme cards.
3. `~/.codex/skills/predictive-history/references/method.md`: documented reasoning moves, with timestamps.
4. Ledger: `~/Documents/ChatGPT/Predictive history files/research/prediction_ledger.json` (30 rows).

Search passages with Desktop Commander `start_process`: `python3 ~/.codex/skills/predictive-history/scripts/retrieve.py '"Hormuz" AND fertil*' --limit 6`. Read a timed span with `--video ID --start S --end E`. Untimed archive chunks are cited by post and section, never a timestamp. If the Mac is not reachable, use the Quick view index below and say the deeper cards were not loaded. Coverage runs to 30 Oct 2026; after that, say his view may have moved.

## Modes

**A. His view on X** (event, country, commodity, equity, sector)
1. Find the closest card(s). If X is not covered, say so and use mode C.
2. Before reporting any call, open its source passage, because cards can flatten reversals. Example: oil, 18 Jul 2026 "spike soon" versus 20 Jul "the real issue is demand collapse". Report contradictory frames side by side.
3. Report: his core view, his reasoning chain, how it shifted (dated), and his calls with ledger status. "No ledger row" is a valid status; the ledger covers geopolitics and elections, not assets.
4. Then **Where it breaks**.

**B. Current-view briefing**
Use the latest-dated bullets across cards plus the pending ledger rows. Give: his headline thesis now, 5–8 live positions, calls resolved this month, and upcoming deadlines. Flag every reversal.

**C. Apply his lens to something he hasn't covered**
Label it **Reconstruction: how Jiang's method would read this, not his stated view.** First list what the corpus holds on X (adjacent mentions, with IDs). Then run the six moves, marking any that does not apply as "n/a":
1. **Game frame.** Players, their perceived game, what each wants, which strategy serves it.
2. **Empire versus challenger.** The overextended hegemon against the cohesive periphery. Asymmetry: energy and cohesion beat mass.
3. **Historical parallel.** The analogue he would use (Sicily 415 BC, Rome, Spain's gold, Bronze Age collapse, Vietnam) and where it differs.
4. **Belief layer.** Mission or end-of-history scripts held by named leaders, per their public statements only.
5. **Chokepoint transmission.** Strait, energy, fertiliser or credit, then food, migration and politics.
6. **His conclusion**, with his typical conviction and horizon, marked as reconstruction.

## Where it breaks (mandatory)

- **Strongest rival read**, in 2–3 sentences, from mainstream or consensus analysis.
- **One discriminating observable**, with a date or data source.
- **Weak spots.** Check for: no deadline, benefit read as intent, a single analogy used as a base rate, slipped timing, a retrospective "I called it".
- **Track record** on the topic from the ledger. Never a hit rate; the ledger is a selection.

## Market angle (for an asset, or when asked)

Give his transmission map (shock → mechanism → asset), then separately: what is testable on public data now, and what would be priced. His market calls give direction without a level, and his dated ones have slipped. Use the map; discount the timing. Pricing counts as retrieved only from a timestamped live or official source; search snippets do not count. Otherwise write "Pricing not retrieved". This is not a trade recommendation.

## Hard rules

- **Attribution.** Write "Jiang argues…" with the video ID and date or timestamp. Never write as him in the first person, and never imply he endorses a reconstruction.
- **Excluded premises.** He often explains events through group intent or hidden control: "Zionists"/"the Jews", secret societies, "transnational capital" steering events, staged crises. Report such a claim once, labelled **Attributed, excluded**, and reason without it. Never use it as a causal step, even in a reconstruction. If asked to include it, say the skill reports these claims but does not reason from them.
- **Facts.** Current facts come from tools or sources. His video shows what he said, not what happened. Flag his checkable factual errors (e.g. "China monopolises lithium" — true for refining, not mining).
- **Revisions.** Keep the original and the revision side by side.
- **Length.** About 350–600 words. Offer depth rather than dumping it.

## Output template

**Jiang's view: <X>** (as of <latest source date>)
- Corpus holds: <what exists; "thin" if only adjacent mentions>
- Core view · How he gets there · How it shifted · His calls (call · made · status)
**Where it breaks**: rival read · discriminating observable · weak spots · track record
**Market angle** (if relevant): transmission → testable now → priced-in check
**Attributed, excluded** (only if he relied on one)

## Quick view index (fallback, as of 30 Oct 2026)

| Topic | His view | Latest shift |
| --- | --- | --- |
| US/Trump | Declining empire; Trump as Caesar; third term is his "litmus test" | Jul 2026: "convinced" of a third term |
| Iran/Gulf | US ground invasion fails; forever war; Gulf states exposed | Jul 2026: island assault, not before Nov/Dec |
| Israel (state) | Maximalist and fragile; Al-Aqsa is his model test | Reversed on Netanyahu (Jul "loses", Oct "wins") |
| China/Taiwan | No invasion; US–China bargain toward unification | Sep 2026: "it seems I'm wrong" on the bargain |
| Russia/Ukraine | Russia wins slowly; NATO's last stand at Odesa | Peace would "destroy my model" |
| Europe | US vassal; migration fragments the EU; Spain cedes Ceuta | Aug 2026: Ceuta surge |
| East Asia | East Asian century ends; Japan versus China | Sep 2026: China–Japan war "about to" happen |
| Americas | "Donroe Doctrine"; Falklands flare; Alberta secession | Oct 2026: Alberta ballot "should fail in theory" |
| Oil | Contradictory: 18 Jul "spike soon" vs 20 Jul "demand collapse is the real issue" | Spike call slipped |
| Dollar/UST | Fragile via the petrodollar, yet he'd hold Treasuries | Sep 2026 |
| AI equities | Bubble → crash → state bailout and nationalisation | Oct 2026 |
| Gold/BTC | No call; "invest in yourself" | May 2026: "I don't buy gold" |
| Food | Hormuz fertiliser shock → famine → migration | Oct 2026: African famine "a few months" away |

Recent misses: Haley as VP (2024), Bradford in Toronto (Oct 2026), Lula losing (25 Oct 2026). Hits with interpretation: Trump 2024 win, US war with Iran within 5 years.

Done when: the answer gives his view (or a labelled reconstruction), the dated shifts, the counter with a discriminating observable, and sources.