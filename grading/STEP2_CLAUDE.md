# grading session, step 2a: blind grading of the Claude reviews (all 20 papers)

Decided by the author on 2026-12-05: grade the Claude arms now; GPT and Carbon are graded later as step 2b with the same RUBRIC.md. To measure drift between the two batches, step 2b re-grades the Claude reviews of 3 papers (see the end).

## Inputs
- Step 1 issues: <project-files>/grading/step1/mainN/issues.json (frozen; check step1_sha256.txt first).
- RUBRIC.md from the step 1 zip (unchanged).
- Claude reviews, review.md only (never give log.json to a grader):
  - main1 to main4: this zip, mainN/<arm>/review.md (check MANIFEST.sha256).
  - main5 to main20: <project-files>/claude_main5-20/runs/mainN/<arm>/review.md.
- Arms: main1 to main5 have armA, armB, armC, armAmax, armBmax; main6 to main20 have armA, armB, armC. Stop if any is missing.

## Blinding
1. For each paper, take the sorted list of its arms and shuffle it with random.Random(20261206 + N) for mainN; assign names X1, X2, ... in the shuffled order.
2. Write the mapping to /home/user/grade/sealed/mapping_2a.json. Post its sha256 in the thread before any grader starts. Do not copy it anywhere a grader can read, and do not open it again until every graded.json exists.
3. Build /home/user/grade/g2a/mainN/ with issues.json, RUBRIC.md and X1.md, X2.md, ... (byte copies of the review.md files). Nothing else.

## Graders
- One fresh agent per paper: Agent tool, subagent_type general-purpose, model opus, effort high. Up to 5 papers at once. No web.
- Prompt: "You are grading AI reviews for a research study. Work only inside /home/user/grade/g2a/mainN/. Read RUBRIC.md and follow it exactly. issues.json holds the real reviewers' issues (frozen). Each X*.md is one AI review of the same paper. Grade every X*.md against issues.json, including the human baseline described in RUBRIC.md, and write graded.json in this folder as RUBRIC.md specifies. Read no other file and do not use the web. Final message: DONE and, for each X, its Top-3 recall and precision."
- Second grader: model sonnet, effort high, same prompt, on the 4 papers random.Random(20261205).sample(sorted(['main1',...,'main20']), 4), in a separate folder /home/user/grade/g2a_second/mainN/ (same inputs), blind to the first grader's output.

## After grading
1. Check every graded.json parses and covers every issue and every X.
2. Freeze: copy all graded.json to <project-files>/grading/step2a/ with step2a_sha256.txt; post the list hash.
3. Only then open mapping_2a.json and map X names back to arms.
4. Compute per paper and arm: Top-3 recall (all issues, consensus issues), full-list recall (by issue and weighted by n_reviewers), precision, number of weaknesses, and the sensitivity with partial = 0 and 1. Human baseline per paper.
5. Pre-registered comparisons (protocol section 5): paired per-paper difference B minus A, C minus A, C minus B on Top-3 recall (primary) and precision (guardrail), mean and CI95 by bootstrap over papers with 10,000 resamples, random.Random(20261208). Count papers where B > A. Amax vs A and Bmax vs B on main1 to main5: direction and mean difference only.
6. Second grader: agreement and Cohen's kappa for top3 levels, full-list levels and precision items; same direction of B minus A on those papers.
7. Write results_2a.md and results_2a.tsv to <project-files>/grading/step2a/. Post a short summary (numbers only).

## Drift check for step 2b (later)
When GPT and Carbon arrive, the step 2b grader of each of the 3 papers random.Random(20261207).sample(sorted(main labels), 3) also gets that paper's Claude reviews again under fresh random names (seed 20261306 + N), mixed with the GPT and Carbon reviews. Report agreement and kappa between the step 2a and step 2b grades of the same Claude reviews, and the change in their Top-3 recall.
