#!/usr/bin/env python3
"""Neon reviews were captured from the Gemini app as page text, so markdown heading marks were lost
or escaped ("7. Score Band, ..." or "\\## 7. ..."). This adds "## " in front of top-level section
title lines only, so extract.py finds the score section. No other text is changed.
A section title line: optional escaped/unescaped #'s, one digit 0-9, ". ", a title that starts with a
letter, at most 120 characters, no ":", and a title that starts with one of the skill's section names
(so numbered weakness items and pasted prompt lines are not taken as sections).
Usage: normalize_neon.py manifest_in.tsv out_dir manifest_out.tsv
"""
import csv, os, re, sys
T = re.compile(r"^\\?#*\s*\\?(#*)\s*([0-9])\.\s+([A-Za-z].{2,118})$")
NAMES = re.compile(r"^(review header|header|summary|three strengths|strengths|desk|weakness|ranked|top 3|"
                   r"questions|score|rating|recommendation|three cheapest|the 3 cheapest|cheapest|audit)", re.I)
src, out_dir, mout = sys.argv[1:4]
os.makedirs(out_dir, exist_ok=True)
rows = [r for r in csv.reader(open(src), delimiter="\t") if r and r[0] != "label"]
with open(mout, "w") as fm:
    fm.write("label\tgroup\tarm\tpath\n")
    for label, group, arm, path in rows:
        lines = open(path, encoding="utf-8").read().splitlines()
        n = 0
        for i, l in enumerate(lines):
            m = T.match(l.strip())
            if m and ":" not in m.group(3) and "**" not in l and NAMES.match(m.group(3)):
                lines[i] = f"## {m.group(2)}. {m.group(3)}"; n += 1
        p = os.path.join(out_dir, f"{label}.md")
        open(p, "w", encoding="utf-8").write("\n".join(lines) + "\n")
        fm.write(f"{label}\t{group}\t{arm}\t{p}\n")
        print(label, n, "headings")
