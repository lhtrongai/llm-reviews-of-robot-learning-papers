#!/usr/bin/env python3
"""Check the public copies against the hashes recorded in LOCK_ALL.txt and the LOCK_SHA256.txt files.
Files marked "substituted" in public_vs_locked_sha256.tsv had local paths and one internal study code
replaced by the fixed table in substitutions.json; this script undoes the table and checks that the
result has the locked sha256. Run from this folder: python3 verify_lock.py"""
import csv, hashlib, json, os, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
subs = json.load(open("substitutions.json"))
bad = 0
for r in csv.DictReader(open("public_vs_locked_sha256.tsv"), delimiter="\t"):
    if r["status"] not in ("same", "substituted"): continue
    t = open(r["public_path"], encoding="utf-8").read()
    for a, z in reversed(subs): t = t.replace(z, a)
    ok = hashlib.sha256(t.encode("utf-8")).hexdigest() == r["sha256_locked_original"]
    bad += not ok
    print(("OK  " if ok else "FAIL"), r["public_path"])
# the per-folder lock files list the locked originals; check they agree with the table
table = {r["public_path"]: r["sha256_locked_original"] for r in csv.DictReader(open("public_vs_locked_sha256.tsv"), delimiter="\t")}
for d in ("extract_main", "extract_neon"):
    for line in open(f"locked/{d}/LOCK_SHA256.txt"):
        h, p = line.split(None, 1); p = p.strip().lstrip("./")
        key = f"locked/{d}/{p}"
        if key in table and table[key] != h: bad += 1; print("FAIL lock list", key)
print("all checks passed" if not bad else f"{bad} failures"); sys.exit(1 if bad else 0)
