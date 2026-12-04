# Sprint 3 plan

- Dates: 2026-12-07 to 2026-12-13 (Iteration 3), one week. Final presentation deadline: 2026-12-24
- Goal: check the five remaining backlog stories against their criteria and accept them, so the whole backlog is done or consciously dropped
- Team: Stanley (Product Owner), Jonas (Scrum Master), SamWang (design lead)

## Backlog for this sprint

| Story | AI estimate | Owner (proposed) | Where it stands |
| --- | --- | --- | --- |
| S04 Template for a new program (#9) | 2 | Stanley | The prototype already supports custom templates. Check both criteria and add a test if one is missing |
| S08 Profiles by tag (#13) | 3 | Jonas | Tags exist (`init --tag`, `profiles.py`). Check the union rule and "which profile enabled it" in the output |
| S16 Query outputs of a module (#22) | 2 | SamWang | Accepted in the Sprint 2 review, close the card |
| S17 Query which modules feed an output (#23) | 2 | SamWang | `rosamta query <output>` exists. Check both criteria |
| S24 Report missing fonts (#39) | not estimated | SamWang | Not built. Font detection differs per OS, so the plan is a warning only, with no installing |

Stories not in the backlog yet: S16 follow-up (mark outputs this machine does not enable), if the PO decides so.

## Planning poker

Hold it as in Sprint 2: votes posted, re-vote when votes are more than one step apart, then the median. Record every vote here.

| Story | AI | Jonas | SamWang | Stanley | Final | Note |
| --- | --- | --- | --- | --- | --- | --- |
| S04 | 2 |  |  |  |  |  |
| S08 | 3 |  |  |  |  |  |
| S17 | 2 |  |  |  |  |  |
| S24 | none |  |  |  |  | New story, nobody has seen an estimate |

## Work beyond the backlog (confirm with the final spec first)

- Windows: run the tests on a Windows runner in CI, or document that Windows is out of scope.
- Update `docs/vision.md` and S18 where they still say hostname instead of Host ID (open item from the Sprint 1 retro).
- A user guide in the README: install, `init`, `preview`, `apply`, exit codes.

## Definition of done

Same as Sprint 2, plus the Sprint 2 retro changes: `Refs #n` in story PRs, review within 24 hours, AI log entry written before review.

## Schedule to the 24 December deadline

Worked back from the presentation on 2026-12-24. The aim is to be done by 22 December, so 23 and 24 December are spare days. Dates assume the final spec asks for the same kind of hand-in as the midterm (report, slides, AI log, repo link, zip). Change them when the spec arrives.

| Date | What | Owner |
| --- | --- | --- |
| Fri 4 to Sun 6 Dec | Close Sprint 2 (`closeout.sh`), hold the Sprint 2 retro, send the final spec | Stanley, Jonas |
| Mon 7 Dec | Sprint 3 planning and planning poker | All |
| 7 to 13 Dec | Sprint 3: S04, S08, S16/S17, S24, plus the extra work above. Daily record every day or two | All |
| Sun 13 Dec | **Code freeze.** After this only bug fixes and docs. Every story is In review or Done | All |
| Mon 14 Dec | Sprint 3 review (PO accepts stories) and retro | Stanley, Jonas |
| 14 to 17 Dec | Write the report sections, AI log and 分工表. Slides outline and first draft | Stanley (report), Jonas (AI log, board evidence), SamWang (slides, demo) |
| Thu 17 Dec | **Docs freeze.** Screenshots of the board, PRs and commits taken | Stanley |
| 18 to 19 Dec | Cross-review of the report, slides and AI log: each member checks someone else's part and every number against the repo | All |
| Sun 20 Dec | Demo script run on a clean clone (`demo.sh`), backup recording | SamWang |
| Mon 21 Dec | Rehearsal 1 with a timer, with questions from the other members | All |
| Tue 22 Dec | Rehearsal 2, fixes, zip and upload check. **Target finish date** | All |
| Wed 23 Dec | Spare day. Do not plan work here | |
| Thu 24 Dec | Deadline | |

Risks:

- The midterm report had errors and a late upload. For this one, upload on 22 December and have a second member confirm the upload.
- If the spec asks for more than the Sprint 3 backlog (for example a new feature set), the code freeze may need to move to 11 December and the backlog be cut. S24 and the Windows work are the first to drop.
