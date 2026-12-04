# Sprint 2 retrospective

- Date: 2026-12-04
- Facilitator: Jonas (Scrum Master)
- Attendees: Stanley (Product Owner), Jonas, SamWang

Draft written from the board, the PRs and `docs/ai-log/06-sprint-2-checks.md`. The team edits it in the retro.

## What went well

- Planning poker: 7 of 8 stories agreed in the first round (Sprint 1: 3 of 12). The re-vote rule from the Sprint 1 retro was used for S22.
- Checking each story against its criteria found real gaps in code we had already "accepted": the S14 and S15 tests passed with the wrong behavior, `rosamta apply --json` failed with a usage error, and several error paths crashed with a traceback (#50, #51, #53, #52).
- New tests were checked by breaking the code and seeing them fail.
- Reviews say what was checked, as the Sprint 1 retro asked. Jonas's review of #52 found the locked-folder case that the AI audit missed.
- CodeRabbit found real problems on #44, #47 and #52.

## What did not go well

- #47 (an S16 test) was linked to S22 in the PR sidebar, so merging it closed S22 without a PO review. The same link problem was on #52.
- #49, #50, #51 and #53 were opened on 2026-11-12 and waited for review for three weeks, after the midterm deadline. They were not rebased on `main`.
- The midterm report had errors and omissions, and one section was uploaded late. We asked the TA to accept a corrected version.
- The Time saved or lost fields in AI log 06 were left empty, and the entries for #41, #44 and #48 were not added.
- #55 (the demo PR for the blocked-merge screenshot) stayed open.

## What AI helped with

- Audit script that triggered each error path (S22), and tests for every case.
- Stronger S14, S15 and S21 tests and the `--json` fix.
- Daily record drafts from the PR and board history.

## What AI got wrong

From `docs/ai-log/06-sprint-2-checks.md`:

- The first health check said #44 and #46 had no review notes and that S03, S10 and S18 skipped In review. Both were false; Jonas caught them.
- The S22 audit missed the locked modules folder. A "fails on main" check ran against the fixed code twice, so it proved nothing.
- A preflight check blocked an `apply` that used to work.
- PR text used `Closes #28` from the template, against the sprint rule.

## What we change in Sprint 3

| Change | Owner |
| --- | --- |
| Story PRs use `Refs #n`, and the author checks the Development sidebar for links before asking for review | Everyone |
| A PR gets a review within 24 hours, or the author asks in the team chat | Everyone |
| A PR author fills the AI log entry and Time saved or lost before asking for review | PR author |
| Rebase on `main` before asking for review | PR author |
| Close demo and screenshot PRs the same day | SamWang |
| Put every hand-in deadline in the sprint plan, with an owner and a day for a final check one day before | Jonas |
