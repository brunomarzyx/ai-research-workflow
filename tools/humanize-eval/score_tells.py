#!/usr/bin/env python3
"""Score short drafts on a checklist of AI-writing tells. Counts patterns; it is not a detector.
Usage: python3 -I score_tells.py file1.txt file2.txt ...  (prints a markdown table)"""
import re, sys, statistics as st

OPENERS = r"i hope this (email|message) finds|i am writing to|i'm writing to|i wanted to (reach out|touch base)|i'm reaching out|i am reaching out|i am excited|i'm excited to|i'm thrilled|i am thrilled|i am passionate|i'm passionate|allow me to|i am pleased to"
HEDGES = r"\b(perhaps|arguably|it seems|it appears|somewhat|potentially|might be|may be|could be|tends to|in some cases|to some extent|i believe|i would say|a bit of|fairly|rather)\b"
SIGNPOST = r"\b(firstly|secondly|additionally|moreover|furthermore|in summary|to summari[sz]e|in conclusion|overall|it is worth noting|it's worth noting|that said|importantly|here's|here is a)\b"
VOCAB = r"\b(delve|tapestry|pivotal|crucial|vibrant|landscape|testament|underscor\w+|showcas\w+|foster\w*|leverag\w+|robust|seamless\w*|multifaceted|intricate|meticulous\w*|garner\w*|bolster\w*|resonat\w+|align with|enhanc\w+|highlighting|valuable insights?|streamlin\w+|synerg\w+|passionate|thrilled)\b"
NEGPAR = r"not just [^.]{0,40}\bbut\b|not only [^.]{0,40}\bbut\b|it'?s not [^.]{0,40}, it'?s|no [a-z]+, no [a-z]+,? just"
DASH = r"—|\s–\s|\s--\s"
COURTESY = r"i'?d be (very |really |so )?(glad|grateful|happy|delighted|thankful)|would be (really |very |greatly )?(useful|helpful|appreciated|grateful)|happy to (meet|talk|chat|help|discuss)|thank you for (your time|taking|confirming)|could you help with|i understand [a-z ]+ (looks|handles)"
CONTR = r"\b\w+'(m|ve|d|ll|re|s|t)\b"
LISTLINE = r"(?m)^\s*(?:[-•*]|\d+[.)])\s+"
TRIAD = r"\b[\w'-]+(?: [\w'-]+){0,2}, [\w'-]+(?: [\w'-]+){0,2},? (?:and|or) [\w'-]+"

def sentences(t):
    t = re.sub(r"\n\s*[-•*\d]+[.)]?\s+", ". ", t)       # list items count as sentences
    parts = re.split(r"(?<=[.!?])\s+|\n\s*\n|\n", t)
    return [p for p in (x.strip() for x in parts) if len(p.split()) >= 2 and not re.fullmatch(r"[\d\s+]+", p)]

def score(t):
    low = t.lower()
    words = len(t.split())
    s = sentences(t)
    L = [len(x.split()) for x in s]
    mean = st.mean(L) if L else 0
    sd = st.pstdev(L) if len(L) > 1 else 0
    c = dict(
        openers=len(re.findall(OPENERS, low)),
        triads=len(re.findall(TRIAD, low)),
        hedges=len(re.findall(HEDGES, low)),
        dashes=len(re.findall(DASH, t)),
        signpost=len(re.findall(SIGNPOST, low)),
        vocab=len(re.findall(VOCAB, low)),
        negpar=len(re.findall(NEGPAR, low)),
    )
    tells = sum(c.values())
    courtesy = len(re.findall(COURTESY, low))
    contr = 100*len(re.findall(CONTR, low))/max(words,1)
    lists = len(re.findall(LISTLINE, t))
    return dict(words=words, sents=len(L), mean=mean, sd=sd, cv=(sd/mean if mean else 0),
                tells=tells, per100=100*tells/max(words,1), courtesy=courtesy, contr=contr, lists=lists, **c)

if __name__ == "__main__":
    rows = []
    for f in sys.argv[1:]:
        r = score(open(f).read()); r["f"] = f.split("/")[-1]; rows.append(r)
    print("| file | words | sents | mean len | sd | cv | openers | triads | hedges | dashes | signpost | vocab | negpar | tells/100w | courtesy | contr/100w | list lines |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['f']} | {r['words']} | {r['sents']} | {r['mean']:.1f} | {r['sd']:.1f} | {r['cv']:.2f} | {r['openers']} | {r['triads']} | {r['hedges']} | {r['dashes']} | {r['signpost']} | {r['vocab']} | {r['negpar']} | {r['per100']:.1f} | {r['courtesy']} | {r['contr']:.1f} | {r['lists']} |")
    n = len(rows)
    if n:
        avg = lambda k: sum(r[k] for r in rows)/n
        print(f"| MEAN | {avg('words'):.0f} | {avg('sents'):.1f} | {avg('mean'):.1f} | {avg('sd'):.1f} | {avg('cv'):.2f} | {avg('openers'):.1f} | {avg('triads'):.1f} | {avg('hedges'):.1f} | {avg('dashes'):.1f} | {avg('signpost'):.1f} | {avg('vocab'):.1f} | {avg('negpar'):.1f} | {avg('per100'):.1f} | {avg('courtesy'):.1f} | {avg('contr'):.1f} | {avg('lists'):.1f} |")
