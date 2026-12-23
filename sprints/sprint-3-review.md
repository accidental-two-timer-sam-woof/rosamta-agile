# Sprint 3 review

- Date: 2026-12-24
- Product Owner: Stanley
- Sprint goal: build stories test-first with an agent, measure coverage and mutation score for the core module, and refactor
- Result: goal met, but later than planned. S24 and S25 were built test-first by an agent and are accepted, two smells were refactored, and the core module was measured. The sprint was planned to end on 2026-12-16, and the last PR (#75) was merged on 2026-12-24.

Draft written from the board, the issues and the PRs. The PO accepted S24, S25, S08 and S17.

## Stories

| Story | Tests | Implementation | Result |
| --- | --- | --- | --- |
| S24 Report missing fonts (#39) | #57: 7 tests, 3 of them fail before the code exists | #74, by an agent | Accepted. The warning names the font and the affected output, and rosamta does not install it |
| S25 Show this machine's profile and enabled outputs (#59) | #69: 5 tests, all fail before the code exists | #75, by an agent | Accepted. `status` meets its four criteria |
| S16b Mark outputs this machine does not enable (#58) | Not started | Not started | Not done. The PO moved it out of this sprint |
| S08 Profiles by tag (#13), check only | In `tests/agent/test_profiles.py` | In the prototype (#33), and `rosamta status` (#75) | Accepted. Run against its three criteria on `main`. The prototype did not show which profile enabled an output; `status` now does |
| S17 Query which modules feed an output (#23), check only | In `tests/agent/test_sync.py` | In the prototype (#33) | Accepted. Run against its two criteria on `main` |

## Refactoring

| Smell | Refactoring | PR | Tests before and after |
| --- | --- | --- | --- |
| Long Method: `build_plan` (#63) | Extract Method, twice: 61 to 36 lines | #72, by an agent | 83 run, no failures |
| Mysterious Name: `Plan.skipped` (#62) | Rename to `left_unapplied` | #73, by hand | 83 run, no failures |

The full list of smells is in `docs/refactoring/smells.md` (#61).

## Coverage and mutation score

`src/rosamta/planner.py`, measured with `scripts/measure.sh`.

| When | Tests | Coverage | Mutants killed |
| --- | --- | --- | --- |
| Before the Sprint 3 changes (`e365a57`) | All, in `tests/agent/` | 99% | 126 of 158 (79.7%) |
| End of the sprint (`6fa7fed`) | All | 99% | 166 of 186 (89.2%) |
| End of the sprint (`6fa7fed`) | `tests/agent/`, 95 tests | 99% | 155 of 186 (83.3%) |
| End of the sprint (`6fa7fed`) | `tests/human/`, 4 tests | 87% | 117 of 186 (62.9%) |

The number of mutants changes when `planner.py` changes, so compare the percentages, not the counts.

The 4 tests in `tests/human/` kill 11 mutants that the 95 tests in `tests/agent/` do not. The measurement on `6fa7fed` was run on two machines, with the same numbers.

## Agent PRs

The PO decided in #71 what counts: Sprint 3 PRs with the label `agent-pr`. Earlier PRs where AI wrote changes to `src/` or `tests/` are counted separately.

| Group | Opened | Merged | Rejected | Closed without a review | Still open |
| --- | --- | --- | --- | --- | --- |
| Sprint 3, label `agent-pr` | 3 | 3 | 0 | 0 | 0 |
| Sprints 1 and 2, AI wrote code or tests | 14 | 13 | 0 | 1 | 0 |

Most common reason for rejection: none, because no PR was rejected.

Sprint 3, none of them changed a test file:

| PR | What | Lines in `src/` | State |
| --- | --- | --- | --- |
| #72 | Extract Method on `build_plan` | +26 -13 | Merged |
| #74 | S24 Report missing fonts | +25 -2 | Merged |
| #75 | S25 `rosamta status` | +23 -3 | Merged |

Sprints 1 and 2: #33, #36, #37, #38, #41, #43, #44, #46, #47, #48, #50, #51, #52 and #53.

- #37 was closed one minute after it was opened, without a review. #38 replaced it.
- A review requested changes on #52. It was revised, approved and then merged.

## PO decisions

- S25 (#75): `status` stays as it is. It shows what the profiles enable, and `preview` and `apply` check the manifest. It lists every enabled output, and `preview` says which ones are not available on this OS.
- S16b (#58): moved out of this sprint.
- S08 (#13) and S17 (#23): accepted, not moved to the backlog.

## Known limits

- Windows is not tested.
- S24 and S25 have no story points, because the planning poker for this sprint was not recorded. There is no velocity for this sprint.
