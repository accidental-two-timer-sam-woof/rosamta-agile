# 10 Code smells and late AI log entries

- Date: 2026-12-23
- Who: SamWang
- Tool and model: Claude Code (Claude Opus 5.6)
- Purpose: write the code smell list (#61, PR #77), and add the missing Sprint 2 entries for #38, #43 and #47 to `06-sprint-2-checks.md`

## Prompt

Summarized; the conversation was in Chinese.

1. Here are the messages from Stanley and Jonas about what is left. What do I need to do?
2. What is a code smell list? Write it first, without a commit.
3. Write the missing AI log entries for my Sprint 2 PRs.

## AI output

- `docs/refactoring/smells.md` with four smells. The AI measured the length of every function in `src/rosamta/` and read the longest ones
- The entries for #38, #43 and #47, and two lines about a CodeRabbit finding for #52. They were written from the saved Claude Code session of 2026-11-11 and 2026-11-12 and from the PRs

## Accepted and rejected

| Item | Decision | Reason | Approved by |
| --- | --- | --- | --- |
| Long Method `build_plan` and Mysterious Name `Plan.skipped` | Accepted | Suggested by Stanley, who fixes them in #72 and #73 | SamWang |
| Duplicated Code: the Host ID message in `cli.py` | Accepted | `init` and `apply` build the same message | SamWang |
| Long Method `cli.main` | Accepted | Stanley asked to check it. It is the longest function in the project | SamWang |
| Keep the decisions listed for #38, #43 and #47, and record the time saved as not measured | Accepted | SamWang did not remember every detail, so Claude Code checked the decisions against the code and the session. There is no time without AI to compare with | SamWang |

## Where the AI was wrong

It first said #38 was drafted only with Claude Code in SamWang's session. The session showed that the first version came from the script for Stanley's #37.

## Time saved or lost

Not measured.
