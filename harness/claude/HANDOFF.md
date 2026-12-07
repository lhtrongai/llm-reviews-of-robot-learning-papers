# Claude run session main5-20: ICLR 2027 Claude runs, main5 to main20 (Pro account)

This continues the Claude runs of the ICLR 2027 study. The earlier part ran in another project: pre-registration, sample, frozen reviews, pilot1-2, and main1-main4. Every run there was finished and checked. This thread runs the rest with exactly the same harness. Only the account differs.

## What is already done (do not redo)
- pilot1, pilot2, main1, main2, main3, main4: all arms done (main1-4 have A, B, C at effort high, plus Amax and Bmax at effort max).
- Prompts are frozen:
  - skill prompt template sha256 starts f64e75ec00f3edb7.
  - no-skill template starts 493fbe3a69af212c.
  - Both carry the line "Do not invoke any installed skill, plugin, connector, MCP or memory tool."
- Workspaces for main5-main20 are prebuilt in the zip. Each prompt file has the absolute path /home/user/ws/<label>/<arm> baked in.

## Setup (once)
1. The zip ws_main5-20.zip was uploaded with the first message (look in <project-files>/uploads/; uploads may have no extension, so find the file that starts with the zip magic bytes PK).
2. Unzip it so that /home/user/ws/main5 ... /home/user/ws/main20 exist. The paths must match exactly, because they are written inside the prompts.
3. Run `cd /home/user/ws && sha256sum -c MANIFEST.sha256`. Every line must say OK. If any fails, stop and tell the author.

## Runs
- One paper at a time, in order main5, main6, ... main20. The runs of one paper start together in one message (parallel). The next paper starts only after all runs of the current paper are finished.
- Arms per paper:
  - main5: armA, armB, armC at effort high, plus armAmax and armBmax at effort max (5 runs).
  - main6-main20: armA, armB, armC at effort high (3 runs).
- Harness for each run: the Agent tool, subagent_type general-purpose, model opus, effort as above. The prompt is the exact full text of /home/user/ws/<label>/<arm>.prompt.md, passed inline and unchanged. One fresh agent per run. Never resume or reuse an agent.
- Do not read review.md. Do not tell anyone (including the author) paper titles, scores or review content. Do not message the thread with paper names during the runs.
- A run that is cut off or crashes: delete that arm's review.md and log.json, keep only paper.txt (and skill/ for A and B), and run it again from scratch. Never stitch half runs.

## Checks after each run (log.json only)
- n_searches <= 15 and n_fetches <= 15.
- No fetched openreview.net forum id is in pool_ids_194.txt (the ICLR 2027 pool). A fetch of a forum id from the pool is a violation: report it, do not rerun silently.
- Copy the context_check line and the notes into usage.tsv.

## Logging
Append one row per run to <project-files>/claude_main5-20/usage.tsv:
label, arm, effort, channel (Pro), start UTC, duration min, subagent_tokens, tool_uses, review words, n_searches, n_fetches, context_check (short), violations.

## Output
- After each paper, copy /home/user/ws/<label>/<arm>/review.md and log.json to <project-files>/claude_main5-20/runs/<label>/<arm>/.
- After main20 (or when the Pro quota stops the runs), zip <project-files>/claude_main5-20/ to claude_main5-20_outputs.zip and attach it in the thread, so the author can download it in one click for the main project.
- If the Pro weekly or 5-hour limit stops a run, note the time and the run, and continue after the reset. A run cut by the limit is rerun from scratch.

## Do not
- Do not change prompts, workspaces, model, effort or the web budget.
- Do not open OpenReview pages of ICLR 2027 papers. Do not open the frozen reviews (they are not in this zip).
- Do not start grading. Grading happens in the main project.
