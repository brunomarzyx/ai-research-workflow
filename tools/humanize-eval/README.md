# humanize-eval

A small pattern counter I use to check whether a draft reads like me. It is not an AI detector and cannot say whether text "passes" one. It counts things a person can see: sentence length, contractions, stacked courtesy phrases, stock openers, hedges, triads, signposting, dashes and a list of stock vocabulary.

```
python3 -I tools/humanize-eval/score_tells.py draft1.txt draft2.txt
```

It prints a markdown table, one row per file plus a mean row. Standard library only.

## First measurement (14 Dec 2026)

Five outreach and admin drafts written by Claude, five emails I wrote myself, then the same five Claude drafts rewritten with the updated `skills/v2/humanize/SKILL.md`. Every number, code and ask in the drafts is unchanged (checked by script for digits and codes, and by reading for the rest).

| Measure | My own emails | Claude drafts, before | Claude drafts, after |
|---|---|---|---|
| Words per email | 57 | 97 | 94 |
| Words per sentence (mean) | 7.7 | 11.3 | 9.4 |
| Sentence length SD | 5.0 | 8.5 | 6.5 |
| Stock-opener, hedge, triad, dash, signpost, vocab hits per 100 words | 1.0 | 0.0 | 0.0 |
| Courtesy phrases per email | 0.0 | 1.6 | 0.8 |
| Contractions per 100 words | 2.6 | 1.8 | 2.1 |
| List lines per email | 0.0 | 1.2 | 0.8 |

What it shows: the old checklist found nothing in the Claude drafts. The gap that remained was rhythm, length and stacked courtesy. The rewrites closed about half of the sentence-length gap and half of the courtesy gap. They did not close the length gap, because the facts and the ask had to stay.

## Limits

- Five emails against five. Treat every figure as a rough reading, not a result.
- The two sets are different kinds of email (my admin emails to a manager or a shop, against Claude's outreach to firms and societies), so part of the gap is register, not authorship.
- I added the courtesy, contraction and list measures after seeing the first baseline, because the original checklist had no signal. That makes the before and after a fit to my own measures, not an independent test.
- The rewrites were done by Claude with the measures in view, not blind.
- No detector was run, and none is claimed.
- The source emails stay private. This folder holds only the counter and the aggregate figures.

## Where the rules came from

The new rules in `humanize` are paraphrased from three MIT-licensed rule sets: [blader/humanizer](https://github.com/blader/humanizer), [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) and [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop). I read their rule lists and ran none of their code.
