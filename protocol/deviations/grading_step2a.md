# Step 2a deviations

1. Blinding leak (minor): g2a/main11/X3.md line 150 is a provenance line naming the skill path, which contains an arm folder name. Kept as a byte copy per STEP2_CLAUDE.md; graders were not told what arm names mean.
2. Usage limit cut-off: the first Opus graders of main18, main19 and main20 (2026-12-05 ~16:23 UTC) ended with an API rate-limit error and no DONE message. Each left a graded.json, moved unread to /home/user/grade/cut/mainN/graded.json (sizes 33190, 36529, 34996 bytes). Per the author's instruction, each paper was regraded from scratch by a fresh agent; no partial grading was reused.
3. Some graders wrote helper scripts under /tmp (outside their folder); none read files other than their inputs, per their reports.
