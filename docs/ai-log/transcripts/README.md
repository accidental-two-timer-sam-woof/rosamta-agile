# Agent transcripts

One file per agent PR (label `agent-pr`), named after the PR number, for example `66.md`. The PR links its file.

Each file has:

- the issue, the branch, the tool and model
- every prompt, as sent
- the agent's replies and the commands it ran, unedited. Long tool output may be cut; say where
- no secrets, tokens or personal data

In Claude Code, `/export` saves the conversation as text.
