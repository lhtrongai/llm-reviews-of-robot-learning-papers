#!/usr/bin/env python3
"""Tiers and tier order per the pre-registration.
Input: eligible.tsv (id<TAB>mean_rating<TAB>n_reviews), the pool after steps 1-7.
Output: tiers.json with q1, q2 and, per tier, ids sorted alphabetically then shuffled
with a fresh random.Random(20261205) per tier. The arXiv push-down is applied afterwards."""
import json, random, sys
import numpy as np

rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
score = {r[0]: float(r[1]) for r in rows}
v = np.array(list(score.values()))
q1, q2 = (float(x) for x in np.quantile(v, [1 / 3, 2 / 3], method="linear"))
tiers = {"low": [], "mid": [], "high": []}
for i, s in score.items():
    tiers["low" if s <= q1 else "mid" if s <= q2 else "high"].append(i)
for t in ("low", "mid", "high"):
    tiers[t].sort()
    random.Random(20261205).shuffle(tiers[t])  # a fresh generator per tier, as registered
json.dump({"n": len(score), "q1": q1, "q2": q2, "sizes": {t: len(x) for t, x in tiers.items()}, "tiers": tiers},
          open(sys.argv[2], "w"), indent=1)
print(len(score), q1, q2, {t: len(x) for t, x in tiers.items()})
