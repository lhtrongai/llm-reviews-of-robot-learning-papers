# grading session step 1 freeze (human review coding, ICLR 2027 main1-main20)

Frozen 2026-12-05 before any AI output was opened in the grading thread.

- Input reviews: frozen_reviews.json, sha256 e0167b312e537c7acbf7f2b8ea47645d30a3f1e399446b599eb44dc818fa83e1 (matches frozen_reviews_sha256.txt)
- RUBRIC.md (unchanged) sha256 08045cda95d66086d4f34ea9479760be12be62a101222c9490575b83dfb2d361
- Coding: one fresh agent per paper, Agent tool, subagent_type general-purpose, model opus (Opus 5.5), effort high, 5 papers at a time, prompt verbatim from CODING.md.
- Workspace per paper held only reviews.json (official reviews, R1.. by creation time, content fields kept, signatures and ids dropped) and complaint-catalog.md.
- step1_sha256.txt: sha256 of each mainN/issues.json. List hash = sha256 of step1_sha256.txt = bd8ced2bcb3fc73a105984abfff6e63fb6c8aa60f4f689c5c42ed84afbbf09c9
- Checks: all 20 files parse; every issue has >= 1 reviewer; n_reviewers equals len(reviewers); reviewer labels valid; per_reviewer consistent with issues.
- Totals: 286 issues, 89 with n_reviewers >= 2, 164 major.
- Deviation noted: the main2 agent wrote a helper script to /tmp/coder/make.py, outside its workspace (write only; it read only its two inputs). main19 adds an extra "quote_by" field.
