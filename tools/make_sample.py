#!/usr/bin/env python3
"""Apply the arXiv push-down (v1 on or before 2026-06-30 goes to the end of its tier, relative order kept)
to the first CHECKED ids of each tier, then interleave: main1 low1, main2 mid1, main3 high1, ..., main19 low7,
main20 mid7; pilot1 = next mid, pilot2 = next low. Usage: make_sample.py tiers.json arxiv_v1.tsv checked_ids.txt out.tsv"""
import json, sys
tiers = json.load(open(sys.argv[1]))["tiers"]
v1 = {l.split()[0]: l.split()[2] for l in open(sys.argv[2]) if l.strip()}
checked = set(open(sys.argv[3]).read().split())
order = {}
for t, ids in tiers.items():
    head = [i for i in ids if i in checked]
    assert ids[:len(head)] == head, "checked ids must be a prefix of the tier order"
    early = lambda i: v1.get(i, "9999") <= "2026-06-30"
    order[t] = [i for i in head if not early(i)] + ids[len(head):] + [i for i in head if early(i)]  # pushed to the end of the tier
rows = []
n = {"low": 7, "mid": 7, "high": 6}
k = {"low": 0, "mid": 0, "high": 0}
seq = []
for r in range(7):
    for t in ("low", "mid", "high"):
        if k[t] < n[t]:
            seq.append((t, order[t][k[t]], k[t] + 1)); k[t] += 1
for j, (t, i, pos) in enumerate(seq, 1):
    rows.append((f"main{j}", i, t, pos))
rows.append(("pilot1", order["mid"][7], "mid", 8))
rows.append(("pilot2", order["low"][7], "low", 8))
with open(sys.argv[4], "w") as f:
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
for t in order:
    print(t, "reserves:", ",".join(order[t][8 if t != "high" else 6:][:4]))
