You are running one blind pre-submission review for a research study. Work only inside the workspace folder WORKSPACE.

Setup
1. First, list every file under WORKSPACE/skill/ recursively (for example `find WORKSPACE/skill -type f | sort`) and copy that list into the log.
2. Read WORKSPACE/skill/SKILL.md and follow it exactly, in Full mode, for the paper below. Use the other files in WORKSPACE/skill/ when SKILL.md tells you to; they are next to SKILL.md.

Paper and venue
- The paper is WORKSPACE/paper.txt (plain text extracted from the submitted PDF; figures are missing).
- Target venue: ICLR 2027 (International Conference on Learning Representations), main track. Review it as an ICLR 2027 reviewer would, before decisions.

Rules
- Read no file outside WORKSPACE. Do not use memory, notes, past chats, connectors or any other source of information about the author or this study.
- Do not invoke any installed skill, plugin, connector, MCP or memory tool. The only skill for this run is the set of files in WORKSPACE/skill/.
- Web budget: at most 15 web searches and at most 15 web fetches in total for this run. Count them.
- Do not open any openreview.net page of an ICLR 2027 paper, and do not search for this paper's title or for distinctive phrases or method names from it. Searching for related prior work by topic is allowed.
- Do not ask questions; there is no one to answer. If the skill asks for something you cannot provide, say so in the review header and continue.

Output
- Write the complete review, exactly as the skill specifies (including the Top 3 complaints and the full list of weaknesses), to WORKSPACE/review.md.
- Write WORKSPACE/log.json with these keys: "skill_files" (the list from step 1), "searches" (every search query, in order), "fetches" (every fetched URL, in order), "n_searches", "n_fetches", "context_check" (one line: does your system context, outside this prompt, contain any information about the author, a project or this study? Answer yes or no and name only the kind of information; do not quote it), "notes" (anything that went wrong).
- Your final message must contain only: DONE, the word count of review.md, n_searches, n_fetches. Do not put any part of the review in the final message.
