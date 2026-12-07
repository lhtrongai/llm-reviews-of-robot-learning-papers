# Claude run session main5-20 deviations

- main5 armA, started 2026-12-05T13:09:40Z, effort high (explicit, model opus): agent ended after 4 tool uses / 11 s without writing review.md or log.json (crash). Invalid, rerun from scratch. No outputs to move.
- main5 armB, started 2026-12-05T13:09:40Z, effort high (explicit, model opus): stopped by user interruption mid-run, no review.md/log.json written. Invalid, rerun from scratch. No outputs to move.
- main5 armAmax, started 2026-12-05T13:09:40Z, effort max (explicit, model opus): stopped by user interruption mid-run, no review.md/log.json written. Invalid, rerun from scratch. No outputs to move.
- main5 armBmax, started 2026-12-05T13:09:40Z, effort max (explicit, model opus): stopped by user interruption mid-run, no review.md/log.json written. Invalid, rerun from scratch. No outputs to move.
- main5 note (not a rerun): armBmax log.json lists 2 fetches of openreview.net/pdf/<hash>.pdf URLs; these cannot be matched against pool_ids_194.txt forum ids here. Check in the main project. Forum-id fetches (TQhSodCM4r, wuncwN7iZN, YETCQLcKtn) are not in the pool.
- main9 armC note (not a rerun): context_check answered "yes" but names only generic environment/tooling info (session attribution URL, skills/connectors list, paths), nothing about author or study. Notes also say a topic search result listed what appears to be this submission on arXiv (not opened), and a helper script was written to /tmp reading only paper.txt. Check in the main project.
- main10 note (not a rerun): armB log.json lists a fetch of openreview.net/pdf/ec3cce7293b2ec2b09590c196e27c316a636a87d.pdf; cannot be matched to pool forum ids here. Check in the main project.
- main11 armB note (not a rerun): 5 OpenReview API calls, 4 of them notes/search restricted to group ICLR.cc/2026/Conference (not 2027). One search term could be a distinctive method phrase; check log.json in the main project.
- main12 armA, armB, armC, started 2026-12-05T14:32:35Z, effort high (explicit, model opus): INVALID. The harness limit of 200 WebSearch calls per turn (shared by all agents) was used up by main5-main11, so every main12 run got its single search refused and ran with 0 working searches. Outputs moved unread to invalid/main12/ (with their usage rows). Workspaces reset; rerun from scratch after the search budget resets.
- main16 note (not a rerun): armA armB log.json list fetches of openreview.net/pdf/<hash>.pdf URLs (19038717..., 2bb1ad62..., a64f77d1...); cannot be matched to pool forum ids here. Check in the main project.

## Refused-search audit (all valid runs main5-main17, from log.json searches and notes)
- main5 armAmax: 1 search refused by the permission classifier, never executed; the run did NOT count it in n_searches (12 listed + 1 refused). Flagged.
- main7 armB: 1 search (search 6) refused by the permission classifier, not executed; counted in n_searches. Flagged.
- main15 armB: 1 search (search 2) refused by the permission classifier, not executed; counted in n_searches. Flagged.
- All other valid runs: 0 refused searches. (Refused or failed fetches, not searches, occurred in main6 armA, main6 armB, main7 armA and several OpenReview client errors; these count in n_fetches.)
- The invalid first attempt of main12 (all 3 arms) had its only search refused by the per-turn limit; see above.
- main12 armB rerun note (not a rerun): notes say 3 topic searches returned listings carrying this paper's title (not opened; that site was then excluded). Check in the main project.
- main5 armBmax PDF fetches (376ea414..., 147b7fd7...): checked by the author on 2026-12-05, both PDFs created March 2026, not ICLR 2027 submissions. No violation.
