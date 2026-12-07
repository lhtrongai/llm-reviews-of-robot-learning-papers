# grading session step 2b-GPT results: blind grading of the GPT reviews (main1 to main20) with the pre-registered drift check

Generated 2026-12-07 after all 20 graded.json files were frozen. Numbers are percentages or percentage points.

## Provenance

- Input zip sha256 eec49198fe28df8d76e77a375814936a9679789d756e14ff2439b65554452775 (matches the posted value); MANIFEST.sha256 72 of 72 OK.
- Step 1 list hash bd8ced2bcb3fc73a105984abfff6e63fb6c8aa60f4f689c5c42ed84afbbf09c9; RUBRIC.md sha256 08045cda95d66086d4f34ea9479760be12be62a101222c9490575b83dfb2d361 (unchanged).
- The 9 Claude drift files (main9, main12, main13 x A, B, C) are byte-identical to the step 2a inputs (checked against the step 2a source hashes).
- Mapping sha256 (posted before grading): 2bab05f0e03015091f2c849b14a5e45de03175d4633888ebe72437a6a43069a7; shuffle random.Random(20261306 + N) over the sorted condition list, names Z1..
- Frozen graded.json list hash (sha256 of step2b_gpt_sha256.txt): 431265209e12c9ea706ce1da87a9218673d1aa65a311cb0c926b80d21fa5639d. Mapping opened only after this freeze.
- Graders: one fresh Opus 5.5 agent per paper, effort high, step 2a prompt with g2b_gpt and Z names, 5 at a time. No grader was cut by a usage limit. No second grader for this batch (per STEP2B_GPT.md; the step 2a Sonnet check covers the rubric).
- Recall recomputed from per-issue levels: matches the grader-reported Top-3 recall for all 69 reviews (no mismatch). Precision and weakness counts are grader-reported.

## Arm means over 20 papers: GPT (this batch) next to Claude (step 2a)

| Arm | GPT Top-3 recall | Claude Top-3 recall | GPT Top-3, consensus | Claude Top-3, consensus | GPT full recall | Claude full recall | GPT precision | Claude precision | GPT weaknesses | Claude weaknesses |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 34.9 | 50.1 | 59.6 | 76.6 | 65.2 | 71.1 | 68.8 | 75.3 | 8.75 | 9.85 |
| B | 35.6 | 43.6 | 60.4 | 67.8 | 66.5 | 71.1 | 70.0 | 72.1 | 8.50 | 9.95 |
| C | 32.2 | 48.2 | 56.7 | 72.9 | 65.2 | 71.8 | 60.3 | 63.7 | 11.65 | 12.65 |

GPT sensitivity (partial = 0 / partial = 1):

| Arm | Top-3 recall | Precision | Full recall, weighted |
|---|---|---|---|
| A | 27.4 / 42.4 | 57.1 / 80.6 | 69.4 |
| B | 25.5 / 45.7 | 58.9 / 81.0 | 70.1 |
| C | 24.5 / 39.9 | 49.8 / 70.8 | 69.1 |

## GPT arm comparisons with the step 2a Claude numbers (20 papers, bootstrap over papers, 10,000 resamples, random.Random(20261208))

| Metric | Comparison | GPT mean [CI95] | GPT higher / lower / tied | Claude 2a mean [CI95] | Claude higher / lower / tied | Same direction |
|---|---|---|---|---|---|---|
| Top-3 recall (primary) | B minus A | +0.7 [-2.2, +3.4] | 10 / 8 / 2 | -6.5 [-10.3, -2.4] | 3 / 15 / 2 | no |
| Top-3 recall (primary) | C minus A | -2.7 [-6.4, +0.4] | 6 / 11 / 3 | -1.9 [-5.9, +2.1] | 5 / 11 / 4 | yes |
| Top-3 recall (primary) | C minus B | -3.4 [-7.8, +0.4] | 6 / 10 / 4 | +4.6 [+0.1, +8.9] | 12 / 5 / 3 | no |
| Precision (guardrail) | B minus A | +1.1 [-3.9, +6.5] | 7 / 10 / 3 | -3.2 [-8.1, +1.9] | 6 / 12 / 2 | no |
| Precision (guardrail) | C minus A | -8.6 [-14.1, -3.2] | 5 / 15 / 0 | -11.5 [-16.2, -6.6] | 1 / 19 / 0 | yes |
| Precision (guardrail) | C minus B | -9.7 [-14.1, -5.4] | 3 / 16 / 1 | -8.3 [-14.0, -3.2] | 6 / 14 / 0 | yes |
| Top-3 recall, consensus | B minus A | +0.8 [-7.5, +9.0] | 6 / 6 / 8 | -8.8 [-14.9, -3.5] | 1 / 11 / 8 | no |
| Top-3 recall, consensus | C minus A | -2.9 [-16.9, +9.0] | 5 / 7 / 8 | -3.7 [-12.8, +4.5] | 5 / 6 / 9 | yes |
| Top-3 recall, consensus | C minus B | -3.7 [-17.8, +8.4] | 6 / 7 / 7 | +5.1 [-3.0, +12.1] | 10 / 3 / 7 | no |
| Full recall | B minus A | +1.3 [-1.5, +4.2] | 9 / 6 / 5 | +0.0 [-2.1, +2.3] | 7 / 7 / 6 | yes |
| Full recall | C minus A | -0.0 [-3.5, +3.4] | 8 / 7 / 5 | +0.7 [-2.4, +3.9] | 9 / 7 / 4 | no |
| Full recall | C minus B | -1.3 [-5.1, +2.0] | 6 / 9 / 5 | +0.7 [-2.4, +3.8] | 8 / 7 / 5 | no |
| Top-3 recall, partial = 0 | B minus A | -1.9 [-4.6, +0.9] | 4 / 10 / 6 | -6.5 [-9.7, -3.2] | 1 / 12 / 7 | yes |
| Top-3 recall, partial = 0 | C minus A | -2.9 [-8.0, +1.6] | 7 / 8 / 5 | -3.2 [-7.9, +1.7] | 4 / 11 / 5 | yes |
| Top-3 recall, partial = 0 | C minus B | -0.9 [-5.5, +3.3] | 7 / 7 / 6 | +3.3 [-1.1, +7.5] | 11 / 5 / 4 | no |
| Top-3 recall, partial = 1 | B minus A | +3.3 [-1.2, +7.5] | 9 / 3 / 8 | -6.5 [-11.7, -1.1] | 3 / 13 / 4 | no |
| Top-3 recall, partial = 1 | C minus A | -2.5 [-5.9, +0.7] | 4 / 8 / 8 | -0.7 [-4.4, +3.1] | 5 / 7 / 8 | yes |
| Top-3 recall, partial = 1 | C minus B | -5.8 [-11.0, -1.3] | 4 / 11 / 5 | +5.9 [+0.8, +11.0] | 10 / 3 / 7 | no |

## GPT vs Claude (descriptive only: different model and harness, two grading batches)

Human baseline (step 1 rotation, exact-issue match, same for both batches): Top-3 recall 16.2. AI Top-3 recall on the same targets: GPT A 38.7, GPT B 38.9, GPT C 35.8; Claude A 54.0, Claude B 46.9, Claude C 52.1.

Within-grader comparison on the drift papers main9, main12, main13 (same grader scored both models in this batch):

| Arm | GPT Top-3 recall | Claude Top-3 recall | GPT minus Claude (per paper 9, 12, 13) | GPT precision | Claude precision | GPT minus Claude precision |
|---|---|---|---|---|---|---|
| A | 37.8 | 48.7 | -11.0 (-3.8, -13.6, -15.4) | 66.7 | 70.7 | -4.1 (-8.3, +1.7, -5.5) |
| B | 38.2 | 45.2 | -7.0 (-23.1, +13.6, -11.5) | 62.0 | 61.7 | +0.4 (+1.1, +10.0, -10.0) |
| C | 38.8 | 49.9 | -11.1 (-19.2, +9.1, -23.1) | 62.7 | 57.8 | +4.9 (-0.4, +22.7, -7.5) |

## Drift check: the 9 Claude reviews (main9, main12, main13 x A, B, C), step 2a grade vs step 2b-GPT grade

| Measure | Agreement | Cohen's kappa | n |
|---|---|---|---|
| Top-3 levels (issue x review) | 87.4 | 0.80 | 111 |
| Full-list levels | 94.6 | 0.89 | 111 |
| Precision items (full-list weaknesses, best level) | 90.8 | 0.84 | 98 |

Change in Top-3 recall per review (2b minus 2a): mean -3.7, range -11.5 to +11.5, mean absolute change 6.3.
Change in precision per review: mean -3.3, range -10.0 to +5.0, mean absolute change 4.4.

| Paper | Arm | Top-3 recall 2a | Top-3 recall 2b | Precision 2a | Precision 2b |
|---|---|---|---|---|---|
| main9 | Claude A | 38.5 | 38.5 | 75.0 | 75.0 |
| main9 | Claude B | 42.3 | 53.8 | 55.0 | 60.0 |
| main9 | Claude C | 53.8 | 53.8 | 69.2 | 65.4 |
| main12 | Claude A | 54.5 | 50.0 | 70.0 | 65.0 |
| main12 | Claude B | 36.4 | 31.8 | 70.0 | 65.0 |
| main12 | Claude C | 31.8 | 22.7 | 54.5 | 54.5 |
| main13 | Claude A | 65.4 | 57.7 | 77.8 | 72.2 |
| main13 | Claude B | 61.5 | 50.0 | 65.0 | 60.0 |
| main13 | Claude C | 80.8 | 73.1 | 63.3 | 53.3 |

## Notes and deviations

1. Model identity visible to graders: GPT A and B reviews name "Codex (GPT-6)" in provenance lines and link skill files; Claude reviews of main9, main12, main13 name "Claude Opus 5.5". Left as is per STEP2B_GPT.md. Arm tokens: a scan of all 69 inputs found none. Within-GPT arm comparisons are not affected by model naming; GPT-vs-Claude differences on the drift papers may carry grader bias.
2. GPT C reviews usually have no provenance header, while GPT A and B reviews do; the presence of a skill-style header may let a grader tell C from A/B (as in step 2a).
3. No second grader for this batch, per STEP2B_GPT.md (the step 2a Sonnet check covers the rubric).
4. Several graders wrote helper scripts under /tmp (outside their folder); none read other inputs, per their reports.
5. Graders differ across papers in how they score Top-3 entries that bundle several weaknesses and in which cross-issue partials they allow for the human baseline; each paper had one grader for all its conditions, so within-paper comparisons are consistent. The human baseline here is recomputed uniformly (exact-issue match) from step 1.
