# Do LLM reviews predict ICLR 2027 reviewer scores and decisions? (prospective, pre-registered)

This folder holds the follow-up study to the main study in this repository. The main study asks whether an LLM reviewer catches the complaints that real reviewers raise. This one asks whether the score in an LLM review ranks papers the way the reviewers and area chairs of ICLR 2027 did.

**Status.** All AI scores were extracted and locked by SHA-256 before ICLR 2027 decisions became public (lock deadline 15/12/2026 23:59 UTC+7; decisions became public on OpenReview on 17/12/2026). Scoring against the decisions is in progress. Results will be added here.

## Design in brief

- Sample: 60 ICLR 2027 robot-learning submissions from the main study's eligible pool (no PDF revision after 5/10/2026, at least 3 reviews), taken in the registered tier order: S1 = the 22 main-study papers (`main1`-`main20`, `pilot1`, `pilot2`), S2 = 20 papers of the skill-v1.4 test (`new1`-`new20`), S3 = 18 further papers (`r13_1`-`r13_19`; `r13_12` was replaced by `r13_19` under the protocol's safety-filter rule and is kept only as group `S3x`).
- Primary arm: Claude Opus 5.5, effort high, review skill A (the base release used in the main study), one fresh agent per paper, at most 15 searches and 15 fetches, forum pages of sampled papers blocked.
- Secondary arms with existing runs: Claude B, C, Amax, Bmax, v1.4; GPT-6.2 Sol (max effort, Codex CLI) A, B, C, v1.4; Gemini 4 Carbon A, B. GPT A covers all 60 papers.
- Descriptive arm: Gemini Neon High through the Gemini app (Temporary chat), skill A attached as files, 60/60 papers. Different harness, no logs; reported side by side only.
- AI variable: the score band each review gives, normalised on the review's own stated scale (`p_score`), with the stated lean (`p_lean`) and the count of BLOCK/MAJOR weaknesses (`p_major`) as alternatives. The score section of each review was cut into a blind snippet under a random code, and two independent extractor agents read every snippet with a fixed prompt; a third pass settled disagreements (median).
- Human variables: mean final reviewer rating (1-4 scale) and the accept/reject decision, fetched after decisions in one batch.
- Analysis (fixed before decisions): Spearman rho between `p_score` and mean rating (H1), AUC of `p_score` for acceptance (H2, primary only with at least 8 accepts and 8 non-accepts), and the AI against a single held-out human reviewer (H3, leave-one-reviewer-out). Bootstrap over papers, 10,000 resamples, seed 20261216.

## Layout

| Path | Contents |
|---|---|
| `protocol/protocol_locked.md` | Pre-registered protocol with its dated change log (Vietnamese). |
| `protocol/protocol_addendum_neon.md` | Addendum for the descriptive Neon arm. |
| `scripts/` | `extract.py` (blind snippets and combine), `EXTRACT_PROMPT.md`, `normalize_neon.py`, `analysis.py` (numpy only), `make_fake.py` and a fake-data test, `build_human.py` (outcome table). |
| `locked/extract_main/` | Locked extraction for Claude and GPT arms (263 reviews): `predictions.tsv`, the three extractor passes, sealed code mapping, review hashes, `LOCK_SHA256.txt`. |
| `locked/extract_neon/` | The same for the Neon arm (60 reviews). |
| `LOCK_ALL.txt` | Master lock: hashes of both lock lists, the scripts and the protocol, with the lock time. |
| `public_vs_locked_sha256.tsv`, `substitutions.json`, `verify_lock.py` | How the public copies relate to the locked files (see below). |

## Checking the lock

Most files here are byte-identical to the locked files. Files that held local paths or an internal study code were copied with a fixed substitution table (`substitutions.json`). `python3 verify_lock.py` undoes that table and checks every such file against its locked SHA-256. The two protocol files had a few personal administrative lines removed and names replaced, so they cannot be checked this way; their locked hashes are listed for the record.

## Held back for now

- Mapping from labels to OpenReview ids, paper text, full AI review texts, the blind score snippets (`snippets.tar`, hashes listed) and the normalised Neon reviews. These follow the main study's release.
- Outcome table and results, until scoring is finished.
