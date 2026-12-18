#!/usr/bin/env python3
"""Acceptance-prediction study extraction of AI score variables (protocol_locked.md, section 4).

Step 1  snippets: extract.py snippets manifest.tsv out_dir
        manifest.tsv: label, group, arm, path_to_review.md
        Writes out_dir/snippets/<code>.txt (the review's score section only, blind to label and arm),
        out_dir/sealed_mapping.tsv (code -> label, group, arm), out_dir/p_major.tsv (deterministic count).
        Codes come from random.Random(20261214).
Step 2  two extractor agents read EXTRACT_PROMPT.md and every snippet, each writes one JSON file
        {code: {scale_min, scale_max, band_low, band_high, lean_level}} (values may be null).
Step 3  combine: extract.py combine out_dir pass1.json pass2.json [pass3.json]
        Writes out_dir/predictions.tsv and out_dir/disagreements.tsv. A code is in disagreement when the
        two passes give p_score that differ by more than 0.05 or different lean levels; with pass3 the
        median of the three p_score values and of the three lean levels is used for those codes.
"""
import csv, json, os, random, re, statistics, sys

LEAN_TO_S = {1: 0.1, 2: 0.3, 3: 0.45, 4: 0.6, 5: 0.8}
HEAD = re.compile(r"^(#{1,4})\s+(.*)$")
SCORE_HEAD = re.compile(r"\b(score|rating)s?\b", re.I)
REC_HEAD = re.compile(r"\b(recommendation|lean)\b", re.I)
WEAK_HEAD = re.compile(r"weakness", re.I)
START_HEAD = re.compile(r"^\W*(\d+[.)]?\s*)?(predicted\s+|overall\s+)?(score|rating|recommendation|lean)", re.I)


def sections(text):
    """List of (level, title, body_lines) for every markdown heading."""
    out, cur = [], None
    for line in text.splitlines():
        m = HEAD.match(line)
        if m:
            cur = [len(m.group(1)), m.group(2), []]
            out.append(cur)
        elif cur is not None:
            cur[2].append(line)
    return out


def score_section(text):
    secs = sections(text)
    bad = re.compile(r"audit|checklist|source|verdict|criteri", re.I)
    # pass 1 (added 12/12, before any extraction): a heading of any level whose title starts with
    # an optional section number and then score/rating/recommendation/lean, e.g. "# 7. Score band".
    # Then the original passes (level >= 2, the word anywhere in the title).
    passes = [(START_HEAD, 1), (SCORE_HEAD, 2), (REC_HEAD, 2)]
    for pat, min_level in passes:
        picked = [s for s in secs if s[0] >= min_level and pat.search(s[1]) and not bad.search(s[1])]
        if picked:
            s = picked[0]
            body = f"{'#' * s[0]} {s[1]}\n" + "\n".join(s[2]).strip()
            if not re.search(r"\b(lean|recommend)", body, re.I):  # add the lean line if it sits elsewhere
                extra = [l for l in text.splitlines() if re.match(r"\W*(\*\*)?(lean|recommendation)\b", l.strip(), re.I)]
                body += ("\n" + "\n".join(extra)) if extra else ""
            return body
    # fallback: every line that names a lean, recommendation, rating or band
    lines = [l for l in text.splitlines() if re.search(r"\b(lean|recommendation|rating|score band|band)\b", l, re.I)]
    return "\n".join(lines).strip()


def count_major(text):
    secs = sections(text)
    body = "\n".join("\n".join(s[2]) for s in secs if WEAK_HEAD.search(s[1]))
    return len(re.findall(r"\b(BLOCK|MAJOR)\b", body))


def cmd_snippets(manifest, out_dir):
    rows = [r for r in csv.reader(open(manifest), delimiter="\t") if r and r[0] != "label"]
    os.makedirs(os.path.join(out_dir, "snippets"), exist_ok=True)
    rng = random.Random(20261214)
    codes = rng.sample(range(1000, 9999), len(rows))
    with open(os.path.join(out_dir, "sealed_mapping.tsv"), "w") as fm, open(os.path.join(out_dir, "p_major.tsv"), "w") as fp:
        fm.write("code\tlabel\tgroup\tarm\tpath\n"); fp.write("label\tarm\tp_major\n")
        for (label, group, arm, path), c in zip(rows, codes):
            text = open(path, encoding="utf-8").read()
            snip = score_section(text)
            if not snip:
                print("WARNING: no score section", label, arm, path)
            open(os.path.join(out_dir, "snippets", f"S{c}.txt"), "w", encoding="utf-8").write(snip + "\n")
            fm.write(f"S{c}\t{label}\t{group}\t{arm}\t{path}\n")
            fp.write(f"{label}\t{arm}\t{count_major(text)}\n")
    print(len(rows), "snippets written")


def p_score(e):
    """Normalized midpoint of the band on the review's own scale; lean mapping if no band."""
    try:
        lo, hi = float(e["band_low"]), float(e["band_high"])
        mn, mx = float(e["scale_min"]), float(e["scale_max"])
        if mx > mn:
            return min(1.0, max(0.0, ((lo + hi) / 2 - mn) / (mx - mn))), "band"
    except (TypeError, ValueError, KeyError):
        pass
    if e.get("lean_level") in LEAN_TO_S:
        return LEAN_TO_S[e["lean_level"]], "lean"
    return None, "missing"


def cmd_combine(out_dir, *passes):
    P = [json.load(open(p)) for p in passes]
    mapping = {r["code"]: r for r in csv.DictReader(open(os.path.join(out_dir, "sealed_mapping.tsv")), delimiter="\t")}
    major = {(r["label"], r["arm"]): r["p_major"] for r in csv.DictReader(open(os.path.join(out_dir, "p_major.tsv")), delimiter="\t")}
    with open(os.path.join(out_dir, "predictions.tsv"), "w") as fo, open(os.path.join(out_dir, "disagreements.tsv"), "w") as fd:
        fo.write("label\tgroup\tarm\tp_score\tp_lean\tp_major\tsource\n"); fd.write("code\tp1\tp2\tlean1\tlean2\n")
        n_dis = 0
        for code, m in sorted(mapping.items()):
            s = [p_score(p.get(code, {})) for p in P]
            leans = [p.get(code, {}).get("lean_level") for p in P]
            dis = (s[0][0] is None or s[1][0] is None or abs(s[0][0] - s[1][0]) > 0.05 or leans[0] != leans[1])
            if dis:
                n_dis += 1
                fd.write(f"{code}\t{s[0][0]}\t{s[1][0]}\t{leans[0]}\t{leans[1]}\n")
            if dis and len(P) >= 3:
                vals = [v for v, _ in s if v is not None]
                ps = statistics.median(vals) if vals else None
                lv = [l for l in leans if l]
                lean = int(statistics.median_low(lv)) if lv else None
                src = "median3"
            else:
                ps, lean, src = s[0][0], leans[0], s[0][1]
            if ps is None:
                print("WARNING: no score for", code, m["label"], m["arm"])
                continue
            fo.write(f"{m['label']}\t{m['group']}\t{m['arm']}\t{ps:.4f}\t{lean or ''}\t{major[(m['label'], m['arm'])]}\t{src}\n")
    print(f"{len(mapping)} codes, {n_dis} disagreements between pass 1 and 2")


if __name__ == "__main__":
    if sys.argv[1] == "snippets":
        cmd_snippets(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "combine":
        cmd_combine(sys.argv[2], *sys.argv[3:])
