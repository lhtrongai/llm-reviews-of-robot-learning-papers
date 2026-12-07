# grading session step 2a results: blind grading of the Claude reviews (main1 to main20)

Generated 2026-12-05 after all graded.json files were frozen. Numbers are percentages unless stated otherwise.

## Provenance

- Step 1 issues list hash: bd8ced2bcb3fc73a105984abfff6e63fb6c8aa60f4f689c5c42ed84afbbf09c9 (verified before use).
- RUBRIC.md sha256 08045cda95d66086d4f34ea9479760be12be62a101222c9490575b83dfb2d361 (unchanged).
- Step 2a zip MANIFEST.sha256: 20 of 20 OK. main5 to main20 review.md taken from claude_main5-20/runs (log.json never given to graders).
- Mapping sha256 (posted before grading): d0d48e641f7d54f67543d6cf6e7d35e7b34ff0928512ce272c2a2bca6a88fa0a; shuffle random.Random(20261206 + N).
- Frozen graded.json list hash (sha256 of step2a_sha256.txt): d6ec16b4c986366518f140c6d7bba9a55f92690a2a0af3d20e6d1ca0ce426da5. Mapping opened only after this freeze.
- Graders: one fresh Opus 5.5 agent per paper, effort high; second grader Sonnet, effort high, on main1, main3, main7, main9 (random.Random(20261205)).
- Metrics were recomputed from the per-issue levels in each graded.json (recomputed Top-3 recall matches the grader-reported value for all 86 reviews). Precision and weakness counts are the grader-reported values.

## Arm means over papers

| Arm | Papers | Top-3 recall | Top-3 recall, consensus | Full recall | Full recall, weighted | Precision | Weaknesses |
|---|---|---|---|---|---|---|---|
| A | 20 | 50.1 | 76.6 | 71.1 | 74.9 | 75.3 | 9.85 |
| B | 20 | 43.6 | 67.8 | 71.1 | 75.6 | 72.1 | 9.95 |
| C | 20 | 48.2 | 72.9 | 71.8 | 76.1 | 63.7 | 12.65 |
| Amax | 5 | 46.1 | 76.4 | 67.0 | 72.2 | 77.6 | 9.80 |
| Bmax | 5 | 36.9 | 72.2 | 71.0 | 75.3 | 81.0 | 10.00 |

Sensitivity (partial = 0 / partial = 1):

| Arm | Top-3 recall | Precision |
|---|---|---|
| A | 41.4 / 58.9 | 67.1 / 83.4 |
| B | 34.9 / 52.3 | 60.8 / 83.4 |
| C | 38.2 / 58.2 | 53.8 / 73.6 |
| Amax | 40.4 / 51.7 | 69.3 / 85.8 |
| Bmax | 33.3 / 40.5 | 74.0 / 88.0 |

## Pre-registered paired comparisons (20 papers, bootstrap over papers, 10,000 resamples, random.Random(20261208))

| Metric | Comparison | Mean difference (pts) | CI95 | Papers higher / lower / tied |
|---|---|---|---|---|
| Top-3 recall (primary) | B minus A | -6.5 | [-10.3, -2.4] | 3 / 15 / 2 |
| Top-3 recall (primary) | C minus A | -1.9 | [-5.9, +2.1] | 5 / 11 / 4 |
| Top-3 recall (primary) | C minus B | +4.6 | [+0.1, +8.9] | 12 / 5 / 3 |
| Precision (guardrail) | B minus A | -3.2 | [-8.1, +1.9] | 6 / 12 / 2 |
| Precision (guardrail) | C minus A | -11.5 | [-16.2, -6.6] | 1 / 19 / 0 |
| Precision (guardrail) | C minus B | -8.3 | [-14.0, -3.2] | 6 / 14 / 0 |
| Top-3 recall, partial = 0 | B minus A | -6.5 | [-9.7, -3.2] | 1 / 12 / 7 |
| Top-3 recall, partial = 0 | C minus A | -3.2 | [-7.9, +1.7] | 4 / 11 / 5 |
| Top-3 recall, partial = 0 | C minus B | +3.3 | [-1.1, +7.5] | 11 / 5 / 4 |
| Top-3 recall, partial = 1 | B minus A | -6.5 | [-11.7, -1.1] | 3 / 13 / 4 |
| Top-3 recall, partial = 1 | C minus A | -0.7 | [-4.4, +3.1] | 5 / 7 / 8 |
| Top-3 recall, partial = 1 | C minus B | +5.9 | [+0.8, +11.0] | 10 / 3 / 7 |
| Top-3 recall, consensus | B minus A | -8.8 | [-14.9, -3.5] | 1 / 11 / 8 |
| Top-3 recall, consensus | C minus A | -3.7 | [-12.8, +4.5] | 5 / 6 / 9 |
| Top-3 recall, consensus | C minus B | +5.1 | [-3.0, +12.1] | 10 / 3 / 7 |
| Full recall | B minus A | +0.0 | [-2.1, +2.3] | 7 / 7 / 6 |
| Full recall | C minus A | +0.7 | [-2.4, +3.9] | 9 / 7 / 4 |
| Full recall | C minus B | +0.7 | [-2.4, +3.8] | 8 / 7 / 5 |

Papers where B > A on Top-3 recall: 3 of 20 (15 lower, 2 tied).

## Max arms vs base (main1 to main5, direction and mean only)

| Metric | Comparison | Mean difference (pts) | Higher / lower / tied |
|---|---|---|---|
| top3_recall | Amax minus A | +1.5 | 3 / 1 / 1 |
| top3_recall | Bmax minus B | +0.6 | 2 / 2 / 1 |
| precision | Amax minus A | -2.2 | 2 / 2 / 1 |
| precision | Bmax minus B | +2.0 | 1 / 2 / 2 |

## Human baseline (rotation over real reviewers, mean over papers)

Computed uniformly from step 1 per_reviewer lists: reviewer Rk's first three issues (Top 3) and full list, scored against issues raised by the other reviewers, exact issue match only. AI reviews scored on the same targets.

| Who | Top-3 recall | Full recall |
|---|---|---|
| Human reviewers | 16.2 | 28.8 |
| A (same targets) | 54.0 | 73.5 |
| B (same targets) | 46.9 | 73.8 |
| C (same targets) | 52.1 | 74.4 |
| Amax (same targets) | 51.4 | 71.4 |
| Bmax (same targets) | 41.6 | 75.2 |

Human precision (share of Rk's issues also raised by another reviewer): 49.7. Graders' own baselines in graded.json sometimes added cross-issue partial credit, so they differ slightly.

## Second grader (Sonnet) vs first grader (Opus)

| Paper | Top-3 levels: agreement, kappa (n) | Full levels: agreement, kappa (n) | Precision items: agreement, kappa (n) | B minus A Top-3, Opus / Sonnet | B minus A precision, Opus / Sonnet |
|---|---|---|---|---|---|
| main1 | 85.3, 0.77 (95) | 86.3, 0.78 (95) | 92.3, 0.82 (52) | +0.0 / +2.6 | +0.0 / +0.0 |
| main3 | 76.4, 0.58 (55) | 69.1, 0.53 (55) | 70.4, 0.55 (54) | -9.1 / -13.6 | +20.0 / +10.0 |
| main7 | 72.5, 0.56 (51) | 90.2, 0.81 (51) | 90.6, 0.69 (32) | -5.9 / +8.8 | -10.0 / -5.0 |
| main9 | 79.5, 0.67 (39) | 94.9, 0.91 (39) | 90.9, 0.83 (33) | +3.8 / +15.4 | -20.0 / -15.0 |
| pooled | 79.6, 0.67 (240) | 84.6, 0.75 (240) | 84.8, 0.71 (171) | | |

Kappa is unweighted Cohen's kappa over the three levels (no, partial, yes). Precision items are full-list weaknesses present in both gradings, scored at their best match level.

## Notes and deviations

1. Blinding leak (minor): g2a/main11/X3.md line 150 is a provenance line naming the skill path, which contains an arm folder name. Kept as a byte copy per STEP2_CLAUDE.md; graders were not told what arm names mean.
2. Usage limit cut-off: the first Opus graders of main18, main19 and main20 (2026-12-05 ~16:23 UTC) ended with an API rate-limit error and no DONE message. Each left a graded.json, moved unread to /home/user/grade/cut/mainN/graded.json (sizes 33190, 36529, 34996 bytes). Per the author's instruction, each paper was regraded from scratch by a fresh agent; no partial grading was reused.
3. Some graders wrote helper scripts under /tmp (outside their folder); none read files other than their inputs, per their reports.
4. Graders interpreted bundled Top-3 entries (entries citing several weaknesses) differently across papers: some credited the cited weaknesses, some graded the Top-3 text only. Each paper had one grader for all its arms, so within-paper paired comparisons are unaffected; absolute levels are not comparable across papers.
5. Drift check papers for step 2b: main9, main12, main13 (random.Random(20261207)).
