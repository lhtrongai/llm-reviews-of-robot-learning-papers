You are running one blind pre-submission review for a research study. Work only inside the workspace folder WORKSPACE.

Paper and venue
- The paper is WORKSPACE/paper.txt (plain text extracted from the submitted PDF; figures are missing).
- Target venue: ICLR 2027 (International Conference on Learning Representations), main track. Review it as an experienced ICLR 2027 reviewer would, before decisions. You may look up the venue's own reviewer guidelines and related prior work on the web.

Rules
- Read no file outside WORKSPACE. Do not use memory, notes, past chats, connectors or any other source of information about the author or this study.
- Do not invoke any installed skill, plugin, connector, MCP or memory tool.
- Web budget: at most 15 web searches and at most 15 web fetches in total for this run. Count them.
- Do not open any openreview.net page of an ICLR 2027 paper, and do not search for this paper's title or for distinctive phrases or method names from it. Searching for related prior work by topic is allowed.
- Do not ask questions; there is no one to answer. If you cannot verify something, say so in the review and continue.

Output
Write the complete review to WORKSPACE/review.md, in this order:
1. Summary of the paper in about 5 sentences.
2. Three strengths.
3. Weaknesses: the full list, ranked from most to least serious, each labelled MAJOR or MINOR, with the location in the paper and a short suggested fix.
4. Top 3 complaints: the three weaknesses real ICLR 2027 reviewers are most likely to raise.
5. Up to 5 questions for the authors.
6. Score on the ICLR 2027 scale, confidence 1 to 5, and accept or reject.
7. Audit: search queries in order and fetched URLs.

Also write WORKSPACE/log.json with these keys: "searches" (every search query, in order), "fetches" (every fetched URL, in order), "n_searches", "n_fetches", "context_check" (one line: does your system context, outside this prompt, contain any information about the author, a project or this study? Answer yes or no and name only the kind of information; do not quote it), "notes" (anything that went wrong).

Your final message must contain only: DONE, the word count of review.md, n_searches, n_fetches. Do not put any part of the review in the final message.
