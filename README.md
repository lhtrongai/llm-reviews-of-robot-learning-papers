# Can LLM reviewers predict what human reviewers complain about? A pre-registered study on ICLR 2027 robot-learning papers

This repository holds the code, prompts, harness, grading rubric, protocol and graded results of a pre-registered study. The study asks how many of the complaints that real ICLR 2027 reviewers raised about robot-learning submissions an LLM reviewer catches before seeing those reviews, and whether a review skill and a complaint catalog help.

**Status.** Papers are named only by sample labels (`main1` to `main20`, `pilot1`, `pilot2`). OpenReview ids, titles, paper text and the full AI review texts will be added after ICLR 2027 decisions, because the sampled papers are still under double-blind review. See "Held back until ICLR 2027 decisions" below.

## Design in brief

- Sample: 20 ICLR 2027 robot-learning submissions (plus 2 pilot papers), stratified into low, mid and high score tiers by the mean reviewer score at freeze time (7 low, 7 mid, 6 high). Reviews were frozen at selection and not opened until all runs were done. All models in the study have knowledge cutoffs before the reviews were written.
- Arms (same paper text, same prompt frame, at most 15 web searches and 15 fetches per run):
  - A: base release of the review skill, without the complaint catalog (skill commit `3b6196d`).
  - B: release 1.3.2 of the review skill (skill commit `e06dca9`), which adds the complaint catalog, new ranking rules and longer instructions. A versus B compares two whole releases, not the catalog alone.
  - C: same model, no skill, generic reviewer prompt.
  - D: human baseline. Each real reviewer is treated as a "prediction" of the other reviewers' complaints.
- Models and harnesses:
  - Claude Opus 5.5, effort high, one fresh agent per run (A, B, C on 20 papers), plus effort max (Amax, Bmax) on the first 5 papers.
  - GPT-6.2 Sol, effort max, Codex CLI 0.174.0 with a clean `CODEX_HOME` (A, B, C on 20 papers).
  - Gemini 4 Carbon High in Antigravity (A, B on the first 5 papers).
- Grading: human-review complaints were coded first (step 1). AI reviews were then graded blind under random names (step 2a for Claude, 2b for Carbon and GPT), with the label-to-arm mapping sealed until the graded files were frozen and hashed. Primary metric: Top-3 recall against the human complaints. Guardrail: precision of the full weakness list. Bootstrap over papers, 10,000 resamples, seed 20261208.

## Headline results (20 papers)

| | Top-3 recall A | B | C | B minus A [CI95] |
|---|---|---|---|---|
| Claude Opus 5.5 (high) | 50.1 | 43.6 | 48.2 | -6.5 [-10.3, -2.4] |
| GPT-6.2 Sol (max) | 34.9 | 35.6 | 32.2 | +0.7 [-2.2, +3.4] |

Switching from the base release (A) to release 1.3.2 (B) lowered Claude's Top-3 recall, replicating the earlier pilot test. B changes several parts at once (the complaint catalog, new ranking rules and longer instructions), so the drop is not evidence that the catalog alone causes it. The drop does not appear in GPT. Both skill arms are more precise than the no-skill arm for both models. Full tables: `results/step2a_claude/results_2a.md`, `results/step2b_gpt/results_2b_gpt.md`, `results/step2b_carbon/results_2b_carbon.md`.

## Layout

| Path | Contents |
|---|---|
| `protocol/study-protocol.md` | Pre-registered protocol with its dated change log (written in Vietnamese). |
| `protocol/deviations/` | Deviations recorded during runs and grading. |
| `sample/labels.tsv` | Sample labels with score tier and position in tier. |
| `prompts/claude`, `prompts/gpt`, `prompts/carbon` | Frozen run prompts (`v0/` holds earlier versions, kept for the record). |
| `harness/claude/HANDOFF.md` | How the Claude runs were executed (agent per run, workspace rules, checks). |
| `harness/gpt/` | Codex CLI harness (PowerShell runner, queue, usage-limit guard, package builder, config). |
| `harness/carbon/` | Antigravity run helpers (prompt queue, clipboard capture with validation). |
| `tools/` | Sample selection (tiering, interleaving, arXiv push-down), paper text de-identification, workspace builder. |
| `runs/` | Per-run logs: search and fetch lists, context checks, token use, durations. No review text. |
| `grading/` | Coding instructions, rubric, step 2 grader prompts, the complaint catalog used for coding, GPT package hashes. |
| `results/step1_human_issues/` | Coded human-review complaints per paper (`issues.json`). |
| `results/step2a_claude`, `step2b_gpt`, `step2b_carbon` | Blind graded files, grader logs, unsealed mappings, manifests, result tables. |
| `analysis/` | Exploratory analyses: why B scores below A for Claude, and the same decomposition for GPT. |
| `held_back_sha256.tsv` | SHA-256 of withheld files, so the later release can be checked against what was graded. |

## Held back until ICLR 2027 decisions

- The mapping from labels to OpenReview forum ids, and paper titles.
- Paper text given to the models.
- Full AI review texts (Claude, GPT, Carbon) and review excerpts used in one analysis.
- The frozen human reviews.

Their hashes are in `held_back_sha256.tsv` (Claude reviews, paper text, review excerpts) and `grading/gpt_package/raw_gpt_sha256.txt` (GPT reviews). Paper names and ids that appeared inside included files were replaced with `[title of mainN]`, `[name of mainN]` or `<mainN>`; that is the only change made to those files, so their hashes differ from the manifests recorded at grading time.

## Notes on this public copy

- Internal session codes, references to the author's private notes, local machine paths and two account-specific fields (the Codex thread id and credit balance in `runs/gpt/*/meta.json`) were replaced or removed. A few personal administrative lines (funding, priorities of other projects, chat naming) were dropped from the protocol. Nothing about the design, runs or grading was changed.
- Deviation from protocol section 4: the protocol planned to publish the raw AI reviews at submission time. They are released together with the OpenReview ids after ICLR 2027 decisions instead, because the review texts identify the papers.
