# grading session, step 1: code the real ICLR 2027 reviews (before any AI output is seen)

This is the first step of grading the ICLR 2027 study (protocol section 5, file study-protocol.md in this zip). All grading runs in this one thread on this account, and every condition is graded with the same model and the same prompts. This step codes the human reviews only. No AI review may be opened in this thread before step 1 is finished and frozen with a hash.

## Blindness rules for this thread
- Do not open anything under <project-files>/claude_main5-20/ (AI outputs of another thread), and do not read any review.md or log.json anywhere, until step 1 is frozen.
- Coding agents read only their own coding workspace.

## Inputs (in this zip)
- frozen_reviews.json: OpenReview notes with replies for 34 forums (20 main + 2 pilot + 12 reserves), fetched 2026-12-05 11:29 UTC, only replies readable by everyone. Check it against frozen_reviews_sha256.txt first (sha256 e0167b31...); stop if it differs.
- sample.tsv: label, forum id, tier. Code main1 to main20 only (pilots and reserves are not analysed).
- complaint-catalog.md: the catalog groups and kinds (same file as the B-arm skill reference).
- study-protocol.md.

## Setup
1. Unzip to /home/user/grade/. Verify the hash.
2. For each mainN, make /home/user/grade/code/mainN/ with reviews.json (only the official reviews of that forum, see below) and a copy of complaint-catalog.md. Nothing else goes in that folder.
   - Official reviews: replies whose invitation ends with "/-/Official_Review". Exclude meta-reviews, decisions, author responses, public comments and reviewer replies in the discussion.
   - Keep each review's content fields (summary, strengths, weaknesses, questions, ratings, confidence) and give reviewers stable labels R1, R2, ... by order of creation time. Drop signatures and ids.

## Coding agents
One fresh agent per paper (Agent tool, subagent_type general-purpose, model opus, effort high). Run up to 5 papers at a time. Prompt (fill N):

---
You are coding real peer reviews for a research study. Work only inside /home/user/grade/code/mainN/. Read reviews.json (the official reviews of one ICLR 2027 paper) and complaint-catalog.md. Read no other file and do not use the web.

Extract every distinct weakness or complaint the reviewers raise (from weaknesses, questions that imply a flaw, and the summary if it criticises). Merge the same complaint raised by several reviewers into one issue. For each issue give: "id" (I1, I2, ...), "issue" (one plain sentence), "group" and "kind" (the closest catalog group and kind; "other" if none fits), "reviewers" (list of R labels that raised it), "n_reviewers", "severity" (major if any reviewer presents it as a main reason against the paper, else minor), "quote" (at most 15 words from one reviewer, for traceability). Also list, per reviewer, the issue ids in the order that reviewer raised them ("per_reviewer").

Write issues.json with keys "issues", "per_reviewer", "n_reviews", "ratings" (each reviewer's overall rating and confidence), "notes". Final message: DONE, number of issues, number with n_reviewers >= 2.
---

## After all 20 papers
- Check every issues.json parses and every issue has at least one reviewer.
- Write <project-files>/grading/step1/ with the 20 issues.json files and step1_sha256.txt (sha256 of each file and of the list). Post the list hash in the thread. This freezes step 1.
- Log per agent: tokens, duration, number of issues, consensus issues, to <project-files>/grading/step1/coding_log.tsv.
- Then stop and say "step 1 frozen". Steps 2 and 3 (blind grading of AI outputs, second grader) start only when the AI outputs arrive in a separate zip.
