# Step 2b-Carbon deviations and limitations

1. Model identity visible to graders: every Carbon review names "Gemini 4 Carbon" and every Claude review names "Claude Opus 5.5" in its own text (provenance sections). STEP2B_CARBON.md cleaned only arm tokens and kept Claude files as byte copies, so this was left as is. Arm (A vs B) labels are not revealed: the only regex hits for arm tokens are false positives (TARMAC, Spearman). Carbon-vs-Claude comparisons may carry grader bias from knowing the model family; Carbon B vs Carbon A is not affected.
2. No second grader for this batch, per STEP2B_CARBON.md (the step 2a Sonnet check covers the rubric).
