# grading session step 2b-Carbon results: blind grading of the Carbon reviews (main1 to main5) with a drift check

Generated 2026-12-06 after the 5 graded.json files were frozen. Numbers are percentages unless stated otherwise. All comparisons are descriptive (direction and mean difference), n = 5 papers.

## Provenance

- Zip MANIFEST.sha256: 23 of 23 OK. Claude A/B files of main1-5 are byte-identical to the step 2a inputs (checked against the step 2a source hashes).
- Step 1 list hash bd8ced2bcb3fc73a105984abfff6e63fb6c8aa60f4f689c5c42ed84afbbf09c9; RUBRIC.md sha256 08045cda95d66086d4f34ea9479760be12be62a101222c9490575b83dfb2d361 (unchanged).
- Mapping sha256 (posted before grading): 7989e9cf354fb2ee11e80e96a2e54527842d615014caf752009619081cc809a8; shuffle random.Random(20262206 + N) over the sorted 4 conditions, names Y1..Y4.
- Frozen graded.json list hash (sha256 of step2b_carbon_sha256.txt): 1d15bbb3155a28200d12fcdb0fa120c6fa10c773ff54836be8be59255b1ded65. Mapping opened only after this freeze.
- Graders: one fresh Opus 5.5 agent per paper, effort high, step 2a prompt with g2b_carbon and Y names. No second grader for this batch (per STEP2B_CARBON.md; the step 2a Sonnet check covers the rubric).
- Metrics recomputed from the per-issue levels in each graded.json (Top-3 recall matches the grader-reported value for all 20 reviews); precision and weakness counts are grader-reported.

## Means over main1 to main5 (same grader per paper for all four conditions)

| Condition | Top-3 recall | Top-3 recall, consensus | Full recall | Full recall, weighted | Precision | Weaknesses | Top-3 recall on human-baseline targets |
|---|---|---|---|---|---|---|---|
| Carbon A | 46.5 | 74.4 | 62.0 | 68.6 | 76.2 | 8.0 | 51.8 |
| Carbon B | 45.2 | 73.6 | 67.7 | 73.7 | 78.6 | 8.4 | 50.7 |
| Claude A | 41.9 | 69.3 | 66.5 | 71.6 | 79.8 | 9.8 | 46.6 |
| Claude B | 36.6 | 61.9 | 65.4 | 70.7 | 79.0 | 10.0 | 41.7 |

Sensitivity (partial = 0 / partial = 1):

| Condition | Top-3 recall | Precision |
|---|---|---|
| Carbon A | 36.5 / 56.5 | 65.0 / 87.5 |
| Carbon B | 38.4 / 51.9 | 68.9 / 88.3 |
| Claude A | 31.6 / 52.3 | 73.6 / 86.0 |
| Claude B | 26.3 / 46.9 | 66.0 / 92.0 |

## Descriptive comparisons (per-paper paired differences, points)

| Metric | Comparison | Mean difference | Higher / lower / tied | Per paper (main1..main5) |
|---|---|---|---|---|
| Top-3 recall | Carbon B minus Carbon A | -1.4 | 2 / 3 / 0 | -2.6, +2.0, -4.5, +5.6, -7.1 |
| Top-3 recall | Carbon A minus Claude A | +4.6 | 4 / 1 / 0 | +5.3, +6.0, +13.6, -5.6, +3.6 |
| Top-3 recall | Carbon B minus Claude B | +8.5 | 4 / 0 / 1 | +0.0, +10.0, +13.6, +8.3, +10.7 |
| Top-3 recall | Claude B minus Claude A | -5.3 | 1 / 4 / 0 | +2.6, -2.0, -4.5, -8.3, -14.3 |
| Precision | Carbon B minus Carbon A | +2.4 | 3 / 2 / 0 | +2.1, +6.2, -6.2, -2.8, +12.5 |
| Precision | Carbon A minus Claude A | -3.5 | 1 / 4 / 0 | -3.8, -3.7, +15.0, -5.0, -20.1 |
| Precision | Carbon B minus Claude B | -0.4 | 3 / 2 / 0 | +8.3, +2.5, -11.3, -2.8, +1.2 |
| Precision | Claude B minus Claude A | -0.8 | 1 / 3 / 1 | -10.0, +0.0, +20.0, -5.0, -8.9 |
| Top-3 recall, consensus | Carbon B minus Carbon A | -0.8 | 1 / 2 / 2 | +8.3, -6.2, +0.0, +0.0, -6.2 |
| Top-3 recall, consensus | Carbon A minus Claude A | +5.1 | 2 / 2 / 1 | -8.3, +37.5, +0.0, -10.0, +6.2 |
| Top-3 recall, consensus | Carbon B minus Claude B | +11.7 | 3 / 1 / 1 | -16.7, +18.8, +50.0, +0.0, +6.2 |
| Top-3 recall, consensus | Claude B minus Claude A | -7.4 | 2 / 3 / 0 | +16.7, +12.5, -50.0, -10.0, -6.2 |
| Full recall | Carbon B minus Carbon A | +5.7 | 4 / 0 / 1 | +5.3, +4.0, +13.6, +5.6, +0.0 |
| Full recall | Carbon A minus Claude A | -4.5 | 2 / 3 / 0 | +5.3, -14.0, +4.5, -11.1, -7.1 |
| Full recall | Carbon B minus Claude B | +2.3 | 2 / 2 / 1 | +15.8, -12.0, +18.2, +0.0, -10.7 |
| Full recall | Claude B minus Claude A | -1.0 | 2 / 2 / 1 | -5.3, +2.0, +0.0, -5.6, +3.6 |
| Top-3 recall, partial = 0 | Carbon B minus Carbon A | +1.9 | 2 / 0 / 3 | +0.0, +4.0, +0.0, +5.6, +0.0 |
| Top-3 recall, partial = 0 | Carbon A minus Claude A | +4.9 | 3 / 1 / 1 | +10.5, +0.0, +18.2, -11.1, +7.1 |
| Top-3 recall, partial = 0 | Carbon B minus Claude B | +12.1 | 5 / 0 / 0 | +5.3, +8.0, +27.3, +5.6, +14.3 |
| Top-3 recall, partial = 0 | Claude B minus Claude A | -5.2 | 1 / 4 / 0 | +5.3, -4.0, -9.1, -11.1, -7.1 |
| Top-3 recall, partial = 1 | Carbon B minus Carbon A | -4.6 | 1 / 3 / 1 | -5.3, +0.0, -9.1, +5.6, -14.3 |
| Top-3 recall, partial = 1 | Carbon A minus Claude A | +4.2 | 2 / 0 / 3 | +0.0, +12.0, +9.1, +0.0, +0.0 |
| Top-3 recall, partial = 1 | Carbon B minus Claude B | +5.0 | 3 / 1 / 1 | -5.3, +12.0, +0.0, +11.1, +7.1 |
| Top-3 recall, partial = 1 | Claude B minus Claude A | -5.4 | 0 / 2 / 3 | +0.0, +0.0, +0.0, -5.6, -21.4 |

The Claude B minus Claude A row is the step 2b grader's view of the same Claude reviews, for context with step 2a.

## Drift check: the 10 Claude reviews (main1-5, A and B), step 2a grade vs step 2b grade

| Measure | Agreement | Cohen's kappa | n |
|---|---|---|---|
| Top-3 levels (issue x review) | 87.4 | 0.79 | 174 |
| Full-list levels | 92.0 | 0.87 | 174 |
| Precision items (full-list weaknesses, best level) | 89.9 | 0.79 | 99 |

Change in Top-3 recall per review (2b minus 2a): mean -1.2 pts, range -16.0 to +9.1, mean absolute change 5.9.
Change in precision per review: mean +0.0 pts, range -10.0 to +15.0.
Claude B minus Claude A on these 5 papers: -8.2 pts in step 2a, -5.3 pts in step 2b.

| Paper | Arm | Top-3 recall 2a | Top-3 recall 2b | Precision 2a | Precision 2b |
|---|---|---|---|---|---|
| main1 | Claude A | 52.6 | 44.7 | 85.0 | 85.0 |
| main1 | Claude B | 52.6 | 47.4 | 85.0 | 75.0 |
| main2 | Claude A | 44.0 | 28.0 | 90.0 | 85.0 |
| main2 | Claude B | 32.0 | 26.0 | 85.0 | 85.0 |
| main3 | Claude A | 36.4 | 40.9 | 65.0 | 60.0 |
| main3 | Claude B | 27.3 | 36.4 | 85.0 | 80.0 |
| main4 | Claude A | 36.1 | 38.9 | 70.0 | 80.0 |
| main4 | Claude B | 30.6 | 30.6 | 60.0 | 75.0 |
| main5 | Claude A | 53.6 | 57.1 | 88.9 | 88.9 |
| main5 | Claude B | 39.3 | 42.9 | 80.0 | 80.0 |

## Notes and deviations

1. Model identity visible to graders: every Carbon review names "Gemini 4 Carbon" and every Claude review names "Claude Opus 5.5" in its own text (provenance sections). STEP2B_CARBON.md cleaned only arm tokens and kept Claude files as byte copies, so this was left as is. Arm (A vs B) labels are not revealed: the only regex hits for arm tokens are false positives (TARMAC, Spearman). Carbon-vs-Claude comparisons may carry grader bias from knowing the model family; Carbon B vs Carbon A is not affected.
2. No second grader for this batch, per STEP2B_CARBON.md (the step 2a Sonnet check covers the rubric).
3. Graders differ across papers in how they score Top-3 entries that bundle several weaknesses; each paper had one grader for all four conditions, so within-paper comparisons are consistent.
4. The pre-registered drift papers main9, main12 and main13 stay for step 2b-GPT.
