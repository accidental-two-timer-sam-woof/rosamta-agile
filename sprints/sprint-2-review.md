# Sprint 2 review

- Date: 2026-12-04
- Product Owner: Stanley
- Sprint goal: accept the 8 Should stories, each checked against its acceptance criteria, and get the midterm hand-in ready
- Result: goal met for the hand-in. All 8 stories are proposed for acceptance below, 21 of 21 points (the PO confirms each row when holding the review).

## Results

Each acceptance criterion has a test named after it in `tests/`. The "Checked in this sprint" column says what the sprint added on top of the Sprint 1 prototype (#33).

| Story | Points | Result | Checked in this sprint |
| --- | --- | --- | --- |
| S03 Override a built-in template (#8) | 2 | Accepted (already Done on the board) | Checked against its criteria and accepted by the PO before this review |
| S10 Preflight checks (#15) | 3 | Accepted with change (already Done) | Missing-font check moved to S24 (#39). Exit code 1 for a failed preflight. S10 test added in #41 and #44 |
| S14 Overwrite a drifted file (#20) | 2 | Accepted | #50: `--overwrite` must write exactly the generated content, and the next apply reports no drift. The old test passed even if an empty file was written |
| S15 Clean up old outputs (#21) | 3 | Accepted | #51: an edited old output is kept, the exit code is 2 (PO decision in `docs/ai-log/04-prototype.md`), and the message names the file. The old test passed with exit code 0 |
| S16 Query outputs of a module (#22) | 2 | Accepted (see PO question below) | #47: the query output names every target path. Unknown name exits non-zero |
| S18 Initialize a new machine (#24) | 3 | Accepted (already Done) | #41: init applies, saves the Host ID and tags, and keeps settings after a failed preflight |
| S21 Machine-readable output (#27) | 3 | Accepted | #46: every JSON error names the file. #48: wrong arguments exit 3 with a JSON error. #53: `rosamta apply --json` works, as the criterion is written, and not only `rosamta --json apply` |
| S22 Actionable error messages (#28) | 3 | Accepted | #52: every error path was triggered (unreadable, non-UTF-8 and FIFO config files, damaged `state.json`, locked folders) and now says what failed, where and what to change. #47 closed this story by mistake; it was reopened and checked here |

Rejected: none.

## Changes and decisions during the sprint

All are in `docs/decisions.md`: preflight exit code 1, Host ID saved on first apply, font check moved to S24, `--json` always prints one JSON document (errors too), exit code 3 for wrong arguments.

## PO question for the review

S16: `rosamta query <module>` lists every output that uses the module, including outputs that this machine does not enable. The criterion says "three enabled outputs", and all three are listed, so it passes as written. Decide one of:

- Keep as is. Accept S16.
- Mark outputs that this machine does not enable. Accept S16 and add a small story to the backlog.

## Known limits

- Windows paths are in the manifest but still not tested on Windows.
- The Time saved or lost fields in `docs/ai-log/06-sprint-2-checks.md` are still empty.

## Velocity

Planned 21 points, done 21 points (Sprint 1: 33 of 33). Sprint 3 plan: `sprints/sprint-3-plan.md`.
