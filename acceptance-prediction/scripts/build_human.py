#!/usr/bin/env python3
"""Build human.tsv (protocol section 5) from the OpenReview batch dump.
Usage: build_human.py decisions_raw.json papers.tsv human.tsv
decisions_raw.json: list of notes from api2.openreview.net/notes?ids=...&details=replies (all batches merged).
Rule 0 is checked by the caller first (a public Decision visible on 2 sample papers)."""
import csv, json, re, sys
raw, papers, out = sys.argv[1:4]
notes = json.load(open(raw))
if isinstance(notes, dict): notes = notes.get("notes", [])
by_id = {n["id"]: n for n in notes}
def num(v):
    if isinstance(v, dict): v = v.get("value")
    if v is None: return None
    m = re.match(r"\s*(\d+(\.\d+)?)", str(v)); return float(m.group(1)) if m else None
rows, miss = [], []
for p in csv.DictReader(open(papers), delimiter="\t"):
    n = by_id.get(p["id"])
    if n is None: miss.append(p["label"]); continue
    reps = n.get("details", {}).get("replies", [])
    inv = lambda r: " ".join(r.get("invitations", []) or [r.get("invitation", "")])
    ratings = [num(r["content"].get("rating")) for r in reps if "Official_Review" in inv(r) and "rating" in r.get("content", {})]
    ratings = [int(x) if x is not None and x == int(x) else x for x in ratings if x is not None]
    dec = [r["content"].get("decision", {}).get("value", "") for r in reps if inv(r).endswith("/Decision") or "/-/Decision" in inv(r)]
    venue = str(n.get("content", {}).get("venue", {}).get("value", ""))
    withdrawn = "withdrawn" in venue.lower() or any("Withdrawal" in inv(r) for r in reps)
    if withdrawn: d = "withdrawn"
    elif dec: d = "accept" if dec[0].lower().startswith("accept") else ("reject" if "reject" in dec[0].lower() else "unknown:" + dec[0])
    else: d = "unknown:no_decision"
    rows.append((p["label"], ",".join(map(str, ratings)), p["ratings_frozen"], d, dec[0] if dec else "", venue))
with open(out, "w") as f:
    f.write("label\tratings_final\tratings_frozen\tdecision\tdecision_raw\tvenue\n")
    for r in rows: f.write("\t".join(r) + "\n")
from collections import Counter
print(len(rows), "papers;", Counter(r[3] for r in rows), "missing:", miss)
