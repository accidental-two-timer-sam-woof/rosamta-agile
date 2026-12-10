# 08 Status, requirements check and test rules

- Date: 2026-12-10
- Who: Jonas
- Tool and model: Claude Code (Claude Opus 5.5)
- Purpose: help the Scrum Master check the team's state and what the project still needs, compare with the Waterfall repo, follow the PO's updates, and fix the test rules so tests an agent drafted are guarded too

## Prompt

Summarized; the conversation was in Chinese.

1. Check the current state, read the project materials again, list what we still have to deliver and whether we are on track.
2. Check again (four times), after the PO's updates.
3. Why back up the transcripts, and why ask who wrote the S24 tests? Keep Stanley's row in the 2026-12-09 record.
4. Are we really not behind? Compare with the Waterfall team.
5. What should I do now?
6. Does anything say an agent may not write tests? If so, adjust.
7. Check that this step has no mistakes.

## AI output

- A list of what the Agile team must still deliver, each with its state in the repo, the PRs and the board
- Four rechecks: #57 got a new commit (`5a4b250`); the PO approved #67 and closed S04, S14, S15, S16, S21 and S22, which moved them to Done
- A comparison with `rosamta-waterfall`: all 9 of its commands are still `todo!()` (69 `todo!()` in its crates), its SDS is at v1.2, and neither repo has a mutation testing setup or a list of code smells yet
- Stanley's row in `daily/2026-12-09.md`, from his review of #67
- This PR: the CI check now also stops an agent PR from changing, deleting or renaming any test already on `main`, and rules 1 and 2 of the Sprint 3 plan say so. Checked in a scratch repo with seven cases: adding a test in `tests/agent/` and changing only `src/` pass; changing, deleting or renaming a test, adding a file to `tests/human/` and changing `tests/helpers.py` fail
- A comparison of #57 with its first version (`1e835b7`): the 7 tests are in the same order, and 9 of the 13 assertion lines are identical
- The review comment for #57

## Accepted and rejected

| Item | Decision | Reason | Approved by |
| --- | --- | --- | --- |
| Status reports and the list of what is still missing | Accepted | | Jonas |
| Stanley's row in the 2026-12-09 record, kept on that date | Accepted | Stanley asked for it in his review of #67 | Jonas |
| Wider CI check and rules 1 and 2 | Accepted | Tests an agent drafted go in `tests/agent/` (rule 3), and the old check did not protect that folder | Jonas |
| Label this PR `agent-pr` and add its transcript | Rejected | Jonas decided this PR is not an agent PR | Jonas |
| Approve #57 but merge it only together with the S24 agent PR | Rejected | Withdrawn: with the agent branch on top of #57, the CI check sees the test file as new and cannot tell whether the agent changed it | Jonas |
| Review of #57: request changes (move the file to `tests/agent/`, say in the PR that Claude Code drafted the tests, check that the macOS job runs) | Accepted | | Jonas |

Jonas read every diff before the push and the review before it was posted.

## Where the AI was wrong

- It gave GitHub's UTC times as Taiwan times: the #57 update it called "yesterday 16:01" was at 00:01 on 2026-12-10.
- Its first draft of the #57 review had three wrong facts: it said the branch was on top of `main` after `main` had moved, that `setUp` was unchanged (the Windows skip was removed), and that no CI run had run on macOS (the first run had, before the S24 tests were collected).
- It named the branch and the commit type `ci`, which CONTRIBUTING does not list.
- It advised merging #57 together with the agent PR (see above).

## Time saved or lost

- With AI: 2 hours 41 minutes on 2026-12-10 up to 15:48, measured from the session log (pauses of more than 30 minutes not counted).
- Without AI, Claude's estimate accepted by Jonas: about 5.5 hours (reading the project materials and listing what is missing 2 hours, the status checks and the Waterfall comparison 1.5 hours, the CI check and its seven cases 1.5 hours, the #57 comparison and review 0.5 hours).
- Saved about 2 hours 50 minutes (5 hours 30 minutes minus 2 hours 41 minutes). The mistakes above were found the same day, and checking them again is in the time with AI.
