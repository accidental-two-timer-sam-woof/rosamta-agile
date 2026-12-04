# Sprint 3 plan

- Dates: to be set (starts after the final-project requirements are confirmed)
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
