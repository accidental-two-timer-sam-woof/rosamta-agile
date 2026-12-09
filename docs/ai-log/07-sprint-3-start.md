# 07 Sprint 3 start: status, board and reviews

- Date: 2026-12-07 and 2026-12-09
- Who: Jonas
- Tool and model: Claude Code (Claude Opus 5.5)
- Purpose: help the Scrum Master check where the team stands at the start of Sprint 3, keep the board up to date, review #56, #57 and #65, and draft the daily record

## Prompt

Summarized; the conversation was in Chinese.

1. Check where the Agile team stands and what is still missing. (2026-12-07)
2. Draft a short comment on #56 that asks the PO to add the missing items to the Sprint 3 plan.
3. Check whether the board is up to date.
4. Check the latest state after the PO's update, and who is assigned what. (2026-12-09)
5. Work through my to-do list one item at a time: the board, the labels, the transcripts folder, the daily record, and the reviews of #65, #56 and #57.

## AI output

- Two status reports from the repo, the PRs, the issues and the board history
- The comment on #56 (2026-12-07)
- Board: the Sprint 3 iteration (9 to 16 December), added with the Sprint 1 and 2 iterations kept; #13, #23, #39 and #58 to #64 put in Sprint 3; bugs #42 and #45 put in Sprint 2
- The labels `rejected:tests-changed`, `rejected:too-big`, `rejected:wrong-behavior` and `rejected:ci`
- #66 (`docs/ai-log/transcripts/`) and the daily record for 2026-12-09
- Review comments for #65, #56 and #57, including a run of the S24 tests on #65's layout in WSL: 3 of 7 fail, as expected before the code exists
- Found that #57's CI did not run `test_fonts.py`, and that `mutation-baseline.sh` and `code-smells.md` are not in the repo

## Accepted and rejected

| Item | Decision | Reason | Approved by |
| --- | --- | --- | --- |
| Comment on #56 listing what the plan did not cover | Accepted after rewrites | Jonas removed a wrong claim about when the plan was written and an offer to add deadlines "as agreed in the retro" (the retro had not been held), and cut it to three sentences | Jonas |
| Board: the Sprint 3 iteration and the issues in it | Accepted | Matches the dates and items in the Sprint 3 plan | Jonas |
| `rejected:*` labels | Accepted | Rule 4 of the Sprint 3 plan | Jonas |
| #66 and the daily record | Accepted, then amended | Jonas read each diff before the push, then asked for wording changes; both were amended before any review | Jonas |
| Push the 2026-11-13 daily record, which was never pushed | Rejected | Its content is already in the 2026-11-12 record, on #52 and in the Sprint 2 review | Jonas |
| Review of #65: approve, with three suggestions (the guard covers only `tests/human/`, it has not run on a real PR, and `main` has no required status checks) | Accepted | | Jonas |
| Review of #56: approve, with four follow-ups (commit the baseline script and the smell list, owners for 16 to 18 December, record the S16 answer, count agent PRs from #1) | Accepted | | Jonas |
| Review of #57: request changes (rebase so CI runs the tests, an agent-drafted file in `tests/human/`, system font folders) | Accepted | | Jonas |

Jonas read every diff before its review was posted, and merged #65 and #56 himself. Every push and PR was approved by Jonas first.

## Where the AI was wrong

- It said the Sprint 3 plan was written before the team knew what it had to cover, from one line in the plan. That was wrong.
- It called 2026-11-13 to 2026-12-09 "almost four months". It is 26 days.
- It offered to add deadlines "as agreed in the retro" before the retro was held.

## Time saved or lost

- With AI: about 1 hour.
- Jonas's estimate without AI: about 3 hours.
- Saved about 2 hours.
