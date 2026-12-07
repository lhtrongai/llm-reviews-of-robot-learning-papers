# grading session, step 2b-GPT: blind grading of the GPT reviews (main1 to main20) with the pre-registered drift check

Decided by the author on 2026-12-07 ("ok chấm tiếp đi"): grade the GPT arm now (GPT/Carbon run session finished 60/60 valid runs). Same RUBRIC.md, same step 1 issues, same procedure as STEP2_CLAUDE.md and STEP2B_CARBON.md unless stated here. This is the last grading batch.

## Inputs (this zip)
- gpt/mainN/armA, armB, armC/review.md for main1 to main20 (60 files): gpt-6.2-sol, effort max, Codex CLI 0.174.0, ChatGPT Plus (GPT/Carbon run session). Byte copies of gpt_runs\mainN\armY\review.md on the author's PC; raw_gpt_sha256.txt lists their hashes.
- claude/mainN/armA, armB, armC/review.md for N = 9, 12, 13 (9 files): byte copies of the Claude high-effort reviews already graded in step 2a (from claude_main5-20/runs). These are the pre-registered drift papers, random.Random(20261207).sample(sorted main labels, 3).
- MANIFEST.sha256 (check first), cleaning_log.tsv.
- Step 1 issues: <project-files>/grading/step1/mainN/issues.json (check step1_sha256.txt, list hash bd8ced2b...). RUBRIC.md as in step 1 (sha256 08045cda...).

## Cleaning
- None was needed. A scan of all 60 GPT files found no arm tokens (armA, armB, armC, skill_arm*), no machine paths (C:\, Users\, Downloads, study*), no tool-UI trace lines and no main-label names. cleaning_log.tsv records the scan. Claude files are byte copies, as in step 2b-Carbon.
- Left as is, as in the earlier batches (graders are never told what arms mean): GPT A and B reviews name "Codex (GPT-6)" in their provenance lines and link skill files such as skill/CALIBRATION.md; 20 files mention the complaint catalog. GPT C reviews usually have no provenance header. Note this in the deviations, as step 2a and 2b-Carbon did.

## Blinding
- For each mainN, take the sorted list of its conditions: ["gpt/armA", "gpt/armB", "gpt/armC"] for most papers, and ["claude/armA", "claude/armB", "claude/armC", "gpt/armA", "gpt/armB", "gpt/armC"] for main9, main12 and main13. Shuffle it with random.Random(20261306 + N) (the seed STEP2_CLAUDE.md pre-registered for the drift reviews, used here for every paper) and name the files Z1, Z2, ... in shuffled order.
- Write /home/user/grade/sealed/mapping_2b_gpt.json, post its sha256 in the thread before any grader starts, keep it out of grader folders, and open it only after all 20 graded.json are frozen.
- Grader folder /home/user/grade/g2b_gpt/mainN/: issues.json, RUBRIC.md, Z1.md, Z2.md, ... (byte copies). Nothing else.

## Graders
- One fresh agent per paper: Agent tool, subagent_type general-purpose, model opus, effort high. Up to 5 papers at once. No web.
- Prompt: the step 2a prompt with g2b_gpt and Z names: "You are grading AI reviews for a research study. Work only inside /home/user/grade/g2b_gpt/mainN/. Read RUBRIC.md and follow it exactly. issues.json holds the real reviewers' issues (frozen). Each Z*.md is one AI review of the same paper. Grade every Z*.md against issues.json, including the human baseline described in RUBRIC.md, and write graded.json in this folder as RUBRIC.md specifies. Read no other file and do not use the web. Final message: DONE and, for each Z, its Top-3 recall and precision."
- No second grader for this batch (same as step 2b-Carbon; the step 2a Sonnet check covers the rubric). Note this in the results.
- A grader cut by a usage limit is rerun from scratch by a fresh agent; partial files go to /home/user/grade/cut/ unread. Log agent id, tokens, duration and tool uses per grader in grader_log_2b_gpt.tsv.

## After grading
1. Check every graded.json parses and covers every issue and every Z. Freeze all 20 to <project-files>/grading/step2b_gpt/ with step2b_gpt_sha256.txt; post the list hash.
2. Only then open mapping_2b_gpt.json and map Z names back to conditions.
3. Per paper and condition: Top-3 recall (all issues, consensus issues), full-list recall (by issue and weighted by n_reviewers), precision, number of weaknesses, sensitivity with partial = 0 and 1, and Top-3 recall on the human-baseline targets. Recompute recall from per-issue levels and report any mismatch with the grader's own numbers.
4. GPT arm comparisons (protocol sub-question 3: does the direction hold for another vendor's model): paired per-paper differences GPT B minus A, C minus A, C minus B on Top-3 recall (primary) and precision (guardrail), plus consensus Top-3, full recall and the two sensitivities. Mean, CI95 by bootstrap over the 20 papers with 10,000 resamples, random.Random(20261208), and papers higher / lower / tied. Put the step 2a Claude numbers for the same comparisons next to them, and state for each whether the direction matches.
5. GPT vs Claude: descriptive only (different model and harness, and two grading batches). Means per arm across the 20 papers next to step 2a; on main9, 12, 13 also the within-grader differences GPT minus Claude per arm.
6. Drift check on the 9 Claude reviews (main9, 12, 13 x A, B, C): step 2b-GPT grade vs step 2a grade of the same review. Agreement and Cohen's kappa on top3 levels, full-list levels and precision items; change in Top-3 recall and precision per review (mean, range, mean absolute change). Same method as results_2b_carbon.md.
7. Write results_2b_gpt.md and results_2b_gpt.tsv and deviations_2b_gpt.md in <project-files>/grading/step2b_gpt/. Zip that folder plus the unsealed mapping into grading_step2b_gpt.zip with a MANIFEST.sha256, attach it, and post a short summary with numbers.
