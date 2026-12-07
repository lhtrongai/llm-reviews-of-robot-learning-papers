# grading session, step 2b-Carbon: blind grading of the Carbon reviews (main1 to main5) with a drift check

Decided by the author on 2026-12-06: grade the Carbon arm now (it is complete), GPT later as step 2b-GPT. Same RUBRIC.md, same step 1 issues, same procedure as STEP2_CLAUDE.md unless stated here.

## Inputs (this zip)
- carbon/mainN/armA/review.md and carbon/mainN/armB/review.md for main1 to main5: Gemini 4 Carbon High answers from Antigravity (GPT/Carbon run session), cleaned as below.
- claude/mainN/armA/review.md and claude/mainN/armB/review.md for main1 to main5: byte copies of the Claude high-effort reviews already graded in step 2a.
- MANIFEST.sha256 (check first), raw_carbon_sha256.txt (hashes of the uncleaned Carbon files), cleaning_log.tsv.
- Step 1 issues: <project-files>/grading/step1/mainN/issues.json (check step1_sha256.txt). RUBRIC.md as in step 1.

## Cleaning applied to the Carbon files before this zip (already done, do not redo)
- Removed the Antigravity activity trace above the first markdown heading (lines such as "Analyzed paper.txt:L1-800", "Searched ..."). These are tool-UI lines, not part of the review.
- Replaced the arm-revealing tokens "skill_armA_merged.md" and "skill_armB_merged.md" with "skill file", and "armA" / "armB" with "arm". Nothing else changed. cleaning_log.tsv lists removed lines and replacements per file.
- Claude files are not cleaned (byte copies), so the drift check compares the same text as step 2a.

## Blinding
- For each mainN (N = 1..5), the 4 reviews (carbon A, carbon B, claude A, claude B) are shuffled with random.Random(20262206 + N) over the sorted list ["carbon/armA", "carbon/armB", "claude/armA", "claude/armB"] and named Y1..Y4.
- Write /home/user/grade/sealed/mapping_2b_carbon.json, post its sha256 before any grader starts, keep it out of grader folders, open it only after all 5 graded.json are frozen.
- Grader folder /home/user/grade/g2b_carbon/mainN/: issues.json, RUBRIC.md, Y1.md..Y4.md. Nothing else.

## Graders
- One fresh agent per paper, subagent_type general-purpose, model opus, effort high, the same prompt as step 2a with g2b_carbon and Y names. All 5 at once is fine. No web.
- No second grader for this batch (the Sonnet check in step 2a covers the rubric); note this in the results.
- A grader cut by a usage limit is rerun from scratch; partial files go to /home/user/grade/cut/ unread.

## After grading
1. Validate and freeze graded.json to <project-files>/grading/step2b_carbon/ with a sha256 list; post the list hash.
2. Unseal the mapping.
3. Report per paper and arm the RUBRIC metrics for Carbon A and Carbon B, and (descriptive only, protocol: direction and mean difference) Carbon B minus Carbon A, Carbon A minus Claude A, Carbon B minus Claude B, all graded by the same agent per paper.
4. Drift check: for the 10 Claude reviews (main1-5, A and B), compare the step 2b grades with the step 2a grades of the same reviews: agreement and Cohen's kappa on top3 levels, full-list levels and precision items, and the change in Top-3 recall and precision per review (mean and range).
5. Write results_2b_carbon.md and .tsv; post a short summary with numbers. Then zip <project-files>/grading/step2b_carbon/ plus the unsealed mapping into grading_step2b_carbon.zip and attach it.
- The pre-registered drift papers main9, main12 and main13 stay for step 2b-GPT.
