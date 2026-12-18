#!/usr/bin/env python3
"""Acceptance-prediction study pre-registered analysis (protocol_locked.md, section 6). numpy only.

Usage: analysis.py predictions.tsv human.tsv out_dir [--arm claude_A] [--boot 10000]

predictions.tsv columns: label, group (S1/S2/S3), arm (claude_A, claude_B, claude_C, claude_Amax,
  claude_v14, gpt_A, ...), p_score (0..1), p_lean (1..5), p_major (int)
human.tsv columns: label, ratings_final (comma list), ratings_frozen (comma list or empty),
  decision (accept / reject / withdrawn)

Primary arm: claude_A. All bootstraps resample papers, seed 20261216.
"""
import csv, json, sys, os
import numpy as np

SEED = 20261216
MIN_CLASS = 8  # H2 is a primary test only with >= 8 accepted and >= 8 not accepted


# ---------- basic statistics ----------
def rankdata(x):
    """Average ranks with ties (same as scipy.stats.rankdata 'average')."""
    x = np.asarray(x, float)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(len(x))
    xs = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and xs[j + 1] == xs[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1
        i = j + 1
    return ranks


def spearman(x, y):
    rx, ry = rankdata(x), rankdata(y)
    if rx.std() == 0 or ry.std() == 0:
        return np.nan
    return float(np.corrcoef(rx, ry)[0, 1])


def auc(score, y):
    """P(score of a positive > score of a negative), ties count 0.5."""
    score, y = np.asarray(score, float), np.asarray(y, int)
    pos, neg = score[y == 1], score[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return np.nan
    diff = pos[:, None] - neg[None, :]
    return float(((diff > 0) + 0.5 * (diff == 0)).mean())


def ci(vals):
    v = np.asarray(vals, float)
    v = v[~np.isnan(v)]
    if len(v) == 0:
        return [np.nan, np.nan]
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


def logistic_lr(X, y, iters=100):
    """Newton-Raphson logistic regression with intercept. Returns (beta, loglik)."""
    X = np.column_stack([np.ones(len(y)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        W = p * (1 - p) + 1e-9
        H = X.T @ (X * W[:, None]) + 1e-6 * np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if np.abs(step).max() < 1e-10:
            break
    p = np.clip(1 / (1 + np.exp(-X @ b)), 1e-12, 1 - 1e-12)
    return b, float(np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)))


def chi2_sf_df1(x):
    """Survival function of chi-square with 1 df, via erfc."""
    from math import erfc, sqrt
    return erfc(sqrt(max(x, 0) / 2))


# ---------- data ----------
def read_tsv(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def parse_ratings(s):
    return [float(v) for v in s.split(",") if v.strip()] if s else []


def load(pred_path, human_path):
    preds = read_tsv(pred_path)
    human = {r["label"]: r for r in read_tsv(human_path)}
    return preds, human


def table(preds, human, arm, groups=None, withdrawn="zero", ratings_col="ratings_final"):
    rows = []
    for r in preds:
        if r["arm"] != arm or r["label"] not in human:
            continue
        if groups and r["group"] not in groups:
            continue
        h = human[r["label"]]
        rat = parse_ratings(h.get(ratings_col, ""))
        if len(rat) < 2:
            continue
        dec = h["decision"].strip().lower()
        if dec == "withdrawn" and withdrawn == "drop":
            ydec = None
        else:
            ydec = 1 if dec == "accept" else 0
        rows.append(dict(label=r["label"], group=r["group"], p=float(r["p_score"]),
                         lean=float(r["p_lean"]) if r.get("p_lean") else np.nan,
                         major=float(r["p_major"]) if r.get("p_major") else np.nan,
                         ratings=rat, ydec=ydec))
    return rows


# ---------- analyses ----------
def h1_h2(rows, key="p", boot=10000, rng=None):
    rng = rng or np.random.default_rng(SEED)
    x = np.array([r[key] for r in rows])
    if key == "major":
        x = -x  # more major weaknesses = lower predicted score
    y = np.array([np.mean(r["ratings"]) for r in rows])
    d_rows = [i for i, r in enumerate(rows) if r["ydec"] is not None]
    d = np.array([rows[i]["ydec"] for i in d_rows])
    xd = x[d_rows]
    n = len(rows)
    out = {"n": n, "rho": spearman(x, y), "n_dec": len(d_rows),
           "n_accept": int(d.sum()), "n_not_accept": int(len(d) - d.sum()),
           "auc": auc(xd, d)}
    out["h2_is_primary"] = out["n_accept"] >= MIN_CLASS and out["n_not_accept"] >= MIN_CLASS
    rb, ab = [], []
    for _ in range(boot):
        idx = rng.integers(0, n, n)
        rb.append(spearman(x[idx], y[idx]))
        if len(d_rows):
            j = rng.integers(0, len(d_rows), len(d_rows))
            ab.append(auc(xd[j], d[j]))
    out["rho_ci"], out["auc_ci"] = ci(rb), ci(ab)
    out["h1_supported"] = out["rho_ci"][0] > 0
    out["h2_supported"] = bool(out["auc_ci"][0] > 0.5) if out["h2_is_primary"] else None
    return out


def loo_once(rows, idx, rng, key="p"):
    """One leave-one-reviewer-out draw on papers idx: returns rho_ai, rho_h, auc_ai, auc_h."""
    xa, xh, t, ya, yh_s = [], [], [], [], []
    for i in idx:
        r = rows[i]
        k = rng.integers(0, len(r["ratings"]))
        others = [v for j, v in enumerate(r["ratings"]) if j != k]
        xa.append(r[key]); xh.append(r["ratings"][k]); t.append(np.mean(others))
        if r["ydec"] is not None:
            ya.append((r[key], r["ydec"])); yh_s.append((r["ratings"][k], r["ydec"]))
    res = [spearman(xa, t), spearman(xh, t)]
    if ya:
        a = np.array(ya); h = np.array(yh_s)
        res += [auc(a[:, 0], a[:, 1]), auc(h[:, 0], h[:, 1])]
    else:
        res += [np.nan, np.nan]
    return res


def h3(rows, boot=10000, draws=2000, rng=None):
    rng = rng or np.random.default_rng(SEED + 1)
    n = len(rows)
    # point estimate: average over random draws of the held-out reviewer, all papers
    pts = np.array([loo_once(rows, range(n), rng) for _ in range(draws)])
    est = np.nanmean(pts, axis=0)
    bs = np.array([loo_once(rows, rng.integers(0, n, n), rng) for _ in range(boot)])
    d_rho, d_auc = bs[:, 0] - bs[:, 1], bs[:, 2] - bs[:, 3]

    def verdict(c):
        if np.isnan(c[0]):
            return "n/a"
        return "AI kem hon mot reviewer" if c[1] < 0 else "AI hon mot reviewer" if c[0] > 0 else "khong tach duoc voi N nay"
    out = {"rho_ai_loo": est[0], "rho_human_loo": est[1], "d_rho": est[0] - est[1], "d_rho_ci": ci(d_rho),
           "auc_ai": est[2], "auc_single_reviewer": est[3], "d_auc": est[2] - est[3], "d_auc_ci": ci(d_auc)}
    out["d_rho_verdict"], out["d_auc_verdict"] = verdict(out["d_rho_ci"]), verdict(out["d_auc_ci"])
    return out


def references(rows):
    m = np.array([np.mean(r["ratings"]) for r in rows if r["ydec"] is not None])
    d = np.array([r["ydec"] for r in rows if r["ydec"] is not None])
    return {"auc_mean_rating": auc(m, d), "acc_always_reject": float(1 - d.mean()) if len(d) else np.nan}


def exploratory(rows):
    rr = [r for r in rows if r["ydec"] is not None]
    out = {}
    if len(rr) >= 10 and 0 < sum(r["ydec"] for r in rr) < len(rr):
        m = np.array([np.mean(r["ratings"]) for r in rr]); p = np.array([r["p"] for r in rr])
        y = np.array([r["ydec"] for r in rr], float)
        z = lambda v: (v - v.mean()) / (v.std() or 1)
        b0, l0 = logistic_lr(z(m)[:, None], y)
        b1, l1 = logistic_lr(np.column_stack([z(m), z(p)]), y)
        lr = 2 * (l1 - l0)
        out["logit_coef_p_score_z"] = float(b1[2]); out["lr_stat"] = lr; out["lr_p"] = chi2_sf_df1(lr)
        # AC deviates from rating order: accepted below the best rejected mean, or rejected above the worst accepted mean
        acc_min = m[y == 1].min(); rej_max = m[y == 0].max()
        dev = [(rr[i]["label"], int(y[i]), float(m[i]), float(p[i])) for i in range(len(rr))
               if (y[i] == 1 and m[i] <= rej_max) or (y[i] == 0 and m[i] >= acc_min)]
        out["ac_deviation_cases"] = dev
    lean = {}
    for r in rr:
        if not np.isnan(r["lean"]):
            k = f"lean{int(r['lean'])}_{'acc' if r['ydec'] else 'notacc'}"
            lean[k] = lean.get(k, 0) + 1
    out["lean_vs_decision"] = lean
    out["share_ai_lean_reject"] = float(np.mean([r["lean"] <= 3 for r in rows if not np.isnan(r["lean"])])) if rows else np.nan
    return out


def paired_arm_diff(preds, human, arm_a, arm_b, boot, rng):
    ta = {r["label"]: r for r in table(preds, human, arm_a)}
    tb = {r["label"]: r for r in table(preds, human, arm_b)}
    common = sorted(set(ta) & set(tb))
    if len(common) < 4:
        return None
    y = np.array([np.mean(ta[l]["ratings"]) for l in common])
    a = np.array([ta[l]["p"] for l in common]); b = np.array([tb[l]["p"] for l in common])
    n = len(common); bs = []
    for _ in range(boot):
        i = rng.integers(0, n, n)
        bs.append(spearman(b[i], y[i]) - spearman(a[i], y[i]))
    return {"n": n, "rho_" + arm_a: spearman(a, y), "rho_" + arm_b: spearman(b, y),
            "d_rho": spearman(b, y) - spearman(a, y), "d_rho_ci": ci(bs)}


def main():
    args = sys.argv[1:]
    boot = 10000
    if "--boot" in args:
        boot = int(args[args.index("--boot") + 1])
    pred_p, hum_p, out_dir = args[0], args[1], args[2]
    os.makedirs(out_dir, exist_ok=True)
    preds, human = load(pred_p, hum_p)
    R = {}
    rows = table(preds, human, "claude_A")
    R["primary"] = h1_h2(rows, "p", boot)
    R["h3"] = h3(rows, boot)
    R["references"] = references(rows)
    # sensitivity
    R["sens_withdrawn_dropped"] = h1_h2(table(preds, human, "claude_A", withdrawn="drop"), "p", boot)
    fr = table(preds, human, "claude_A", ratings_col="ratings_frozen")
    if len(fr) >= 10:
        R["sens_frozen_ratings"] = h1_h2(fr, "p", boot)
    R["alt_p_lean"] = h1_h2([r for r in rows if not np.isnan(r["lean"])], "lean", boot)
    R["alt_p_major"] = h1_h2([r for r in rows if not np.isnan(r["major"])], "major", boot)
    for g in ("S1", "S2", "S3"):
        rg = [r for r in rows if r["group"] == g]
        if len(rg) >= 5:
            R[f"group_{g}"] = h1_h2(rg, "p", boot)
    # secondary arms
    rng = np.random.default_rng(SEED + 2)
    arms = sorted({r["arm"] for r in preds})
    for a in arms:
        if a != "claude_A":
            ra = table(preds, human, a)
            if len(ra) >= 5:
                R[f"arm_{a}"] = h1_h2(ra, "p", boot)
    for a, b in [("claude_A", "claude_B"), ("claude_A", "claude_C"), ("claude_A", "claude_v14"),
                 ("claude_A", "claude_Amax"), ("gpt_A", "gpt_B"), ("gpt_A", "gpt_C"), ("gpt_A", "gpt_v14")]:
        if a in arms and b in arms:
            res = paired_arm_diff(preds, human, a, b, boot, rng)
            if res:
                R[f"diff_{a}_vs_{b}"] = res
    R["exploratory"] = exploratory(rows)
    with open(os.path.join(out_dir, "results.json"), "w") as f:
        json.dump(R, f, indent=1, default=lambda o: None if (isinstance(o, float) and np.isnan(o)) else str(o))
    p = R["primary"]
    print(f"N={p['n']} rho={p['rho']:.3f} {p['rho_ci']}  AUC={p['auc']:.3f} {p['auc_ci']} "
          f"(accept {p['n_accept']}, not {p['n_not_accept']}, H2 primary={p['h2_is_primary']})")
    h = R["h3"]
    print(f"H3 d_rho={h['d_rho']:.3f} {h['d_rho_ci']} -> {h['d_rho_verdict']}; "
          f"d_auc={h['d_auc']:.3f} {h['d_auc_ci']} -> {h['d_auc_verdict']}")


if __name__ == "__main__":
    main()
