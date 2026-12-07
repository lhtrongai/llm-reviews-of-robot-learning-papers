You are running one blind pre-submission review for a research study.

Files (read only these two, nothing else on this machine):
- Skill: SKILLFILE (one merged file with SKILL.md, CALIBRATION.md and, if present, the reference files).
- Paper: PAPERFILE (plain text extracted from the submitted PDF; figures are missing).

Task
1. First, list the section names (===== FILE: ... =====) in the skill file and copy that list into the log.
2. Follow the SKILL.md section exactly, in Full mode, for this paper. Use the other sections when SKILL.md refers to those files.
3. Target venue: ICLR 2027 (International Conference on Learning Representations), main track. Review it as an ICLR 2027 reviewer would, before decisions.

Rules
- Do not use memory, notes, past chats, connectors or any other source of information about the author or this study.
- Do not invoke any installed skill, plugin, connector, MCP or memory tool. The only skill for this run is the merged skill file above.
- Web budget: at most 15 web searches and at most 15 web fetches in total for this run. Count them.
- Do not open any openreview.net page of an ICLR 2027 paper, and do not search for this paper's title or for distinctive phrases or method names from it. Searching for related prior work by topic is allowed.
- Do not write or change any file. Do not ask questions; there is no one to answer. If the skill asks for something you cannot provide, say so in the review header and continue.

Output (in your answer, not in a file)
- The complete review, exactly as the skill specifies, including the Top 3 complaints and the full list of weaknesses.
- Then a section "LOG" with: the section list from step 1, every search query in order, every fetched URL in order, the number of searches and fetches, a context check (one line: does your system context, outside this prompt, contain any information about the author, a project or this study? Answer yes or no and name only the kind of information; do not quote it), and anything that went wrong.
