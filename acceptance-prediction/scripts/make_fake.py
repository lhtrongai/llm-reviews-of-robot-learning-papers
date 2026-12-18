#!/usr/bin/env python3
"""Fake data to test analysis.py before real data exist. Not used for any result."""
import numpy as np, sys
rng = np.random.default_rng(1)
out = sys.argv[1]
P = open(f"{out}/predictions.tsv", "w"); H = open(f"{out}/human.tsv", "w")
P.write("label\tgroup\tarm\tp_score\tp_lean\tp_major\n"); H.write("label\tratings_final\tratings_frozen\tdecision\n")
for i in range(60):
    q = rng.normal()
    k = rng.choice([3, 3, 3, 4])
    rat = np.clip(np.round(2.2 + 0.7 * q + rng.normal(0, 0.7, k)), 1, 4).astype(int)
    m = rat.mean()
    dec = "accept" if rng.random() < 1 / (1 + np.exp(-4 * (m - 2.7))) else ("withdrawn" if rng.random() < 0.1 else "reject")
    g = "S1" if i < 22 else "S2" if i < 42 else "S3"
    for arm, noise in [("claude_A", 0.8), ("gpt_A", 1.0)] + ([("claude_B", 0.9), ("claude_C", 1.2)] if g == "S1" else []):
        s = 1 / (1 + np.exp(-(0.6 * q + rng.normal(0, noise))))
        lean = int(np.clip(np.round(1 + 4 * s), 1, 5))
        P.write(f"fake{i}\t{g}\t{arm}\t{s:.3f}\t{lean}\t{max(0, int(4 - 3 * s + rng.normal()))}\n")
    H.write(f"fake{i}\t{','.join(map(str, rat))}\t{','.join(map(str, rat))}\t{dec}\n")
