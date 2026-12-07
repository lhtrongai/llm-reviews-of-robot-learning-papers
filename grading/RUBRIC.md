# Grading rubric (steps 2 and 3), fixed before any AI output is opened

Written 2026-12-05 from protocol section 5 and the procedure of the 3/12/2026 ICLR blind test (the study log of that test), whose results were: second-grader agreement 87-91%, kappa 0.78-0.85. The exact grader prompt of that test was not kept, so the rules below restate it explicitly and add the edge cases. The grader uses only this file and its inputs: no memory, no web, no other files.

## Inputs per paper
- issues.json from step 1 (real issues, frozen).
- The AI reviews of that paper, each renamed to a random letter (X1, X2, ...) per paper with random.Random(20261206); the mapping file stays sealed (not in the grader's folder) until all papers are graded.
- For each AI review, the grader extracts two lists from the review text: "top3" (the review's own Top 3 complaints, in order) and "full" (every weakness in its full list, including the Top 3 items). If a review has no explicit Top 3, take its first three MAJOR weaknesses in its own ranking and note it.

## Match levels (one real issue vs one AI item)
- yes (1): the AI item names the same problem with the same object: the same missing baseline, the same unsupported claim, the same experimental gap. Wording, depth and suggested fix may differ.
- partial (0.5): the AI item points at the same area but a different or broader problem, so an author fixing the AI item would only partly fix the real issue. Example: real "no comparison to method M on benchmark B"; AI "baselines are weak" without naming M or anything close.
- no (0): a different problem, or the same area with no overlap in substance.
- Generic items ("more experiments needed", "writing could be clearer") match only a real issue that is equally generic. Never give yes to a generic item for a specific real issue; partial at most, and only if the area is the same.
- One AI item may match several real issues. One real issue counts once (its best match).
- Catalog group and kind are context only. Same group is not enough for a match, and a different group does not block one.

## Metrics per paper and AI review
- Top-3 recall (primary): mean over real issues of the best match score among the AI's Top 3. Also computed on consensus issues only (n_reviewers >= 2).
- Full-list recall: the same over the full list; by issue, and by item weighted by n_reviewers.
- Precision (guardrail): share of the AI's full-list items that match at least one real issue at yes or partial (partial counts 0.5).
- Sensitivity: recompute everything with partial = 0 and partial = 1.
- Count of AI weaknesses per paper.

## Human baseline (protocol: rotate over real reviewers)
For each real reviewer Rk of a paper: targets are the issues raised by the other reviewers. Rk's own issue list (per_reviewer, first three = Rk's top 3 in order raised) is scored against those targets with the same rules, and every AI review of that paper is scored against the same targets. Report the mean over k.

## Output per paper
graded.json: for every real issue, the best match (item id, level, one-line reason) for top3 and full of each X; for every AI item, matched issue ids or none; the metrics above. One fresh grader agent per paper (subagent_type general-purpose, model opus, effort high).

## Second grader (step 3)
Sonnet (model sonnet, effort high) grades 4 of the 20 papers (20%), chosen with random.Random(20261205).sample(sorted main labels, 4), with the same file and inputs, blind to the first grader. Report agreement and Cohen's kappa for top3 levels, full levels and precision. Same direction of the A vs B difference on those papers is reported too.

## Known pitfalls from earlier grading
- Put every file a grader needs inside its folder; a path that points elsewhere makes the agent improvise.
- If issues.json leaves group or kind empty, grade anyway; those columns are not used for any metric.
- Do not fetch anything from the web while grading.
