# Step 2b-GPT deviations and limitations

1. Model identity visible to graders: GPT A and B reviews name "Codex (GPT-6)" in provenance lines and link skill files; Claude reviews of main9, main12, main13 name "Claude Opus 5.5". Left as is per STEP2B_GPT.md. Arm tokens: a scan of all 69 inputs found none. Within-GPT arm comparisons are not affected by model naming; GPT-vs-Claude differences on the drift papers may carry grader bias.
2. GPT C reviews usually have no provenance header, while GPT A and B reviews do; the presence of a skill-style header may let a grader tell C from A/B (as in step 2a).
3. No second grader for this batch, per STEP2B_GPT.md (the step 2a Sonnet check covers the rubric).
4. Several graders wrote helper scripts under /tmp (outside their folder); none read other inputs, per their reports.
