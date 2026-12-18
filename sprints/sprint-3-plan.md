# Sprint 3 plan

- Dates: 2026-12-09 to 2026-12-16 (Iteration 3). Final presentation deadline: 2026-12-24, target finish 2026-12-22
- Goal: meet the final spec for the Agile team: stories built test-first with an agent, coverage and mutation score for the core module, refactoring, and the evidence for the comparison
- Team: Stanley (Product Owner), Jonas (Scrum Master), SamWang (design lead)
- Source: `Final_Project_2026.pdf`. The Waterfall SDS and STS belong to the other sub-team

## Rules for this sprint

1. **Test-first.** For a new story a human writes the failing tests, or reviews tests an agent drafted, opens a PR with only the tests, and merges it. Tests a human wrote go in `tests/human/`; drafted ones go in `tests/agent/` (rule 3). Then an agent implements the story on its own branch.
2. **The agent never edits those tests and never merges.** A CI check fails an agent PR that changes any file under `tests/human/`, or changes, deletes or renames any file under `tests/` that is already on `main`. If it fails, revert and redo.
3. **Agent-written tests go in `tests/agent/`**, even if a human edits them. The existing tests move there in one PR (`git mv`, no content change), because an agent drafted them.
4. **Agent PRs get the label `agent-pr`.** Each rejected one gets a reason label (`rejected:tests-changed`, `rejected:too-big`, `rejected:wrong-behavior`, `rejected:ci`, ...). We count opened, merged and rejected, and the most common reason.
5. **Every agent PR links its transcript** in `docs/ai-log/transcripts/<pr>.md`. No secrets in prompts.
6. A human reviews the diff, not the agent's explanation, and says what was checked.

## Plan items for the final spec

| Item | What | Owner | Date |
| --- | --- | --- | --- |
| P1 Baseline | Coverage and mutation score of the core module (`planner.py`, to confirm). Measured on 2026-12-07: 93% line and branch coverage overall, 116 of 158 mutants killed (73%) in `planner.py`. Run `mutation-baseline.sh` for your own numbers | Stanley | Done on Mac by 2026-12-09 |
| P2 Test layout and CI | PR: move existing tests to `tests/agent/`, add `tests/human/`, add the CI check for rule 2, create the labels, add the mutmut config and `docs/ai-log/transcripts/` | Jonas | 2026-12-10 |
| P3 Agent stories (3) | S24 and two more new stories (below), each as human tests PR, agent PR, review, merge | Stanley (human tests), SamWang and Jonas (review) | 2026-12-10 to 2026-12-13 |
| P4 Code smells | Name at least three smells in the code, each with file, size or metric, and the refactoring from the Ch.9 catalogue that fixes it. Candidates (to verify by reading): `cli.main` is long and does parser setup, JSON guessing and dispatch; `planner.build_plan` has nested drift and take-over conditions; reason texts are repeated magic strings | SamWang | 2026-12-11 |
| P5 Hand refactoring | One refactoring in the IDE, tests green before and after (record the test count), its own PR | Stanley | 2026-12-14 |
| P6 Agent refactoring | One refactoring done by an agent on its own branch, tests green before and after, its own PR with transcript | SamWang | 2026-12-15 |
| P7 Final measurement | Coverage and mutation score again, split human vs agent test files. Kill the survivors that matter with human tests | Jonas | 2026-12-15 |
| P8 Agent PR counts | Table of agent PRs: opened, merged, rejected, top rejection reason. Backfill from #29 to #56 | Jonas | 2026-12-16 |
| P9 Board demo | Pick one story to show end to end: story, its tests, PR, review, merge | SamWang | 2026-12-18 |
| P10 Sprint 3 review and retro | PO acceptance and retro | Stanley, Jonas | 2026-12-16 |

## Backlog: keep or drop

The Could stories S04, S08 and S17 already work in the prototype and have tests, so they cannot be built test-first and do not count as agent stories.

| Story | Decision | Reason |
| --- | --- | --- |
| S24 Report missing fonts (#39) | **Keep, agent story 1** | New behavior, nothing in the code yet, and the criterion is clear |
| S16 follow-up: mark outputs this machine does not enable (new issue) | **Keep, agent story 2, if the PO answers yes** | New behavior, small. Needs the PO answer first |
| A third small new story chosen in planning, for example `--json` for `query` | **Keep, agent story 3** | Gives three agent PRs so the counts mean something |
| S08 Profiles by tag (#13) | **Keep as verification only** | Tests exist (tags, union). Only the "which profile enabled it" line needs checking, about an hour |
| S17 Query which modules feed an output (#23) | **Keep as verification only** | `query` already handles outputs and a test exists. Check the unknown-output criterion |
| S04 Template for a new program (#9) | **Drop from this sprint, close as already accepted** | One test already shows a new template follows module values. Re-checking the second criterion is a few minutes inside S08's review |
| Windows CI | **Drop** | Not in the spec. Say in the report that Windows is not tested |
| `docs/vision.md` hostname wording | **Keep, small** | Open item from the Sprint 1 retro, 10 minutes, Jonas |

## Planning poker

Hold it as in Sprint 2 (re-vote when votes are more than one step apart, then the median). Record the votes in this table.

| Story | AI | Jonas | SamWang | Stanley | Final | Note |
| --- | --- | --- | --- | --- | --- | --- |
| S24 | none |  |  |  |  | New story |
| S16 follow-up | none |  |  |  |  | New story |
| Third story | none |  |  |  |  | Chosen in planning |
| S08 check | 3 |  |  |  |  | Verification only |
| S17 check | 2 |  |  |  |  | Verification only |

## Schedule to the deadline

| Date | What |
| --- | --- |
| 2026-12-09 | Merge #56. Sprint 3 planning and poker. Sprint 2 retro |
| 2026-12-10 | P2 merged. First human tests PR |
| 2026-12-10 to 12-13 | Agent stories, one at a time |
| **Sun 2026-12-13** | **Code freeze for stories** |
| 2026-12-14 to 12-15 | Hand and agent refactoring, final measurement |
| **Wed 2026-12-16** | **Sprint 3 review and retro. Code freeze for everything** |
| 2026-12-16 to 12-18 | Report, one-page AI log, 分工表, transcript appendix, slides |
| **Fri 2026-12-18** | **Docs freeze.** Screenshots of the board, PRs, reviews, merges |
| 2026-12-19 to 12-20 | Cross-review of every number against the repo. Demo on a clean clone, backup recording |
| 2026-12-21 | Rehearsal 1 with a timer and questions to any member |
| **Tue 2026-12-22** | Rehearsal 2, zip `TeamName_FinalProject.zip`, upload, a second person checks it. **Target finish** |
| 2026-12-23, 12-24 | Spare. Deadline on the 24th |

## Risks

- If every agent PR merges, "most common rejection reason" is "none". One of the stories should be one the agent may get wrong.
- If the spec's deadline means presenting on the 24th, rehearsals move up one day.
- Mutation runs take about 20 seconds for the core module, so measure often.

## Definition of done

Same as Sprint 2, plus: `Refs #n` in story PRs, review within 24 hours, AI log entry and transcript written before review, tests green before and after every refactoring.
