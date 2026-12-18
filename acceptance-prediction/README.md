# Do LLM reviews predict ICLR 2027 reviewer scores and decisions? (prospective, pre-registered)

This folder holds the follow-up study to the main study in this repository. The main study asks whether an LLM reviewer catches the complaints that real reviewers raise. This one asks whether the score in an LLM review ranks papers the way the reviewers and area chairs of ICLR 2027 did.

**Status.** All AI scores were extracted and locked by SHA-256 before ICLR 2027 decisions became public (lock deadline 15/12/2026 23:59 UTC+7; decisions became public on OpenReview on 17/12/2026). Outcomes were fetched on 17/12/2026 13:05 UTC and scored on 18/12/2026 with the locked `analysis.py`, unchanged.

## Design in brief

- Sample: 60 ICLR 2027 robot-learning submissions from the main study's eligible pool (no PDF revision after 5/10/2026, at least 3 reviews), taken in the registered tier order: S1 = the 22 main-study papers (`main1`-`main20`, `pilot1`, `pilot2`), S2 = 20 papers of the skill-v1.4 test (`new1`-`new20`), S3 = 18 further papers (`r13_1`-`r13_19`; `r13_12` was replaced by `r13_19` under the protocol's safety-filter rule and is kept only as group `S3x`).
- Primary arm: Claude Opus 5.5, effort high, review skill A (the base release used in the main study), one fresh agent per paper, at most 15 searches and 15 fetches, forum pages of sampled papers blocked.
- Secondary arms with existing runs: Claude B, C, Amax, Bmax, v1.4; GPT-6.2 Sol (max effort, Codex CLI) A, B, C, v1.4; Gemini 4 Carbon A, B. GPT A covers all 60 papers.
- Descriptive arm: Gemini Neon High through the Gemini app (Temporary chat), skill A attached as files, 60/60 papers. Different harness, no logs; reported side by side only.
- AI variable: the score band each review gives, normalised on the review's own stated scale (`p_score`), with the stated lean (`p_lean`) and the count of BLOCK/MAJOR weaknesses (`p_major`) as alternatives. The score section of each review was cut into a blind snippet under a random code, and two independent extractor agents read every snippet with a fixed prompt; a third pass settled disagreements (median).
- Human variables: mean final reviewer rating (1-4 scale) and the accept/reject decision, fetched after decisions in one batch.
- Analysis (fixed before decisions): Spearman rho between `p_score` and mean rating (H1), AUC of `p_score` for acceptance (H2, primary only with at least 8 accepts and 8 non-accepts), and the AI against a single held-out human reviewer (H3, leave-one-reviewer-out). Bootstrap over papers, 10,000 resamples, seed 20261216.

## Results

The score in the primary arm ranks papers in the same direction as the ICLR reviewers, but it does not separate accepted from rejected papers by the registered criterion, and a single human reviewer predicts the decision better.

| Test (Claude A, N = 60) | Estimate | 95% CI | Registered verdict |
|---|---|---|---|
| H1: Spearman rho, `p_score` vs mean final rating | 0.444 | [0.192, 0.662] | Supported (CI above 0) |
| H2: AUC of `p_score` for acceptance (15 accepted, 45 not) | 0.681 | [0.500, 0.851] | Not supported (lower bound not above 0.5) |
| H3: rho of AI minus rho of one held-out reviewer | -0.116 (0.420 vs 0.536) | [-0.403, 0.188] | Not separable at this N |
| H3: AUC of AI minus AUC of one held-out reviewer | -0.220 (0.681 vs 0.900) | [-0.416, -0.031] | AI worse than one reviewer |

- Reference points: the mean reviewer rating gives an AUC of 0.991 for the decision; always predicting reject is right for 75% of papers.
- H2 sits on the boundary. Dropping the one withdrawn paper (registered sensitivity analysis) moves the lower bound to 0.501. The verdict follows the primary analysis, in which the withdrawn paper counts as not accepted.
- Secondary arms, descriptive only: GPT A (N = 59) rho 0.243 [-0.009, 0.472], AUC 0.560 [0.414, 0.695]; Neon A (N = 60, different harness) rho 0.514 [0.307, 0.682], AUC 0.728 [0.585, 0.857].
- Exploratory: adding `p_score` to the mean rating in a logistic model of the decision does not improve it (likelihood ratio 0.187, p = 0.67). Claude A leans reject (lean level 2 or 3) on every paper.
- `p_score` takes few distinct values (8 for Claude A, 4 for GPT A and Neon A), so many papers tie, which limits both rho and AUC.

All numbers, including the sensitivity analyses, per-group results and paired arm differences, are in `results/results.json`. Its two verdict strings are in Vietnamese without diacritics: "khong tach duoc voi N nay" (not separable at this N) and "AI kem hon mot reviewer" (AI worse than one reviewer).

## Layout

| Path | Contents |
|---|---|
| `protocol/protocol_locked.md` | Pre-registered protocol with its dated change log (Vietnamese). |
| `protocol/protocol_addendum_neon.md` | Addendum for the descriptive Neon arm. |
| `scripts/` | `extract.py` (blind snippets and combine), `EXTRACT_PROMPT.md`, `normalize_neon.py`, `analysis.py` (numpy only), `make_fake.py` and a fake-data test, `build_human.py` (outcome table). |
| `locked/extract_main/` | Locked extraction for Claude and GPT arms (263 reviews): `predictions.tsv`, the three extractor passes, sealed code mapping, review hashes, `LOCK_SHA256.txt`. |
| `locked/extract_neon/` | The same for the Neon arm (60 reviews). |
| `results/human.tsv` | Outcome table by label: reviewer ratings at fetch time and at freeze time, decision, venue. |
| `results/results.json` | Output of `scripts/analysis.py` on the locked predictions and `results/human.tsv` (see Reproducing the results below). |
| `LOCK_ALL.txt` | Master lock: hashes of both lock lists, the scripts and the protocol, with the lock time. |
| `public_vs_locked_sha256.tsv`, `substitutions.json`, `verify_lock.py` | How the public copies relate to the locked files (see below). |

## Reproducing the results

```
{ cat locked/extract_main/predictions.tsv; tail -n +2 locked/extract_neon/predictions.tsv; } > all_predictions.tsv
python3 scripts/analysis.py all_predictions.tsv results/human.tsv out/ --boot 10000
```

This rebuilds `results/results.json` byte for byte (SHA-256 01b27ed0f833bd2e7d8e28019493a943399aa57112db0ad420c64a1fc1c0f180). The script needs only Python 3 and numpy; the seed is fixed inside.

## Checking the lock

Most files here are byte-identical to the locked files. Files that held local paths or an internal study code were copied with a fixed substitution table (`substitutions.json`). `python3 verify_lock.py` undoes that table and checks every such file against its locked SHA-256. The two protocol files had a few personal administrative lines removed and names replaced, so they cannot be checked this way; their locked hashes are listed for the record.

## Held back for now

- Mapping from labels to OpenReview ids, paper text, full AI review texts, the blind score snippets (`snippets.tar`, hashes listed) and the normalised Neon reviews. These follow the main study's release.
