# Code smells

Four places in `src/rosamta/` that work correctly but are hard to read or change (#61). Smell and refactoring names follow Ch.9. Line numbers are for `main` at `85b1d2f`, before #72 and #73. Function lengths count every line from `def` to the end of the function.

| # | Smell | Where | Refactoring | Status |
| --- | --- | --- | --- | --- |
| 1 | Long Method | `planner.py:44` `build_plan` | Extract Method | #72, by an agent |
| 2 | Mysterious Name | `planner.py:40` `Plan.skipped` | Rename | #73, by hand |
| 3 | Duplicated Code | `cli.py:110` and `cli.py:133` | Extract Method | Not fixed |
| 4 | Long Method | `cli.py:149` `main` | Extract Method | Not fixed |

## 1. Long Method: `build_plan`

- **Evidence:** 61 lines, the second longest function in the project. It loads the config and the state, decides what to do with each enabled output, and then decides what to do with old outputs. The drift and take-over checks are nested four levels deep inside the first loop.
- **Why it matters:** the rules that protect a user's hand edits are in the middle of a long function, so they are hard to find and to change safely.
- **Fix:** Extract Method, twice. #72 moves the old outputs loop to `_plan_old_outputs` and the choice for an existing file to `_decide_existing`.

## 2. Mysterious Name: `Plan.skipped`

- **Evidence:** the property is true when any change is `SKIP` or `KEEP`. `KEEP` is an old output that rosamta leaves in place, which is not a skipped output.
- **Why it matters:** `cmd_apply` uses it to choose exit code 2. A reader would expect only skipped outputs to cause that, but kept ones do too.
- **Fix:** Rename. #73 changes it to `left_unapplied`, which covers both cases.

## 3. Duplicated Code: the Host ID message

- **Evidence:** `cmd_apply` (line 110) and `cmd_init` (line 133) build the same message, `this machine's Host ID is ... (saved in ...)`. Both do it right after saving the settings.
- **Why it matters:** a change to the wording must be made twice. If one is missed, `init` and `apply` say different things.
- **Fix:** Extract Method. Move the message to one helper that both commands call.

## 4. Long Method: `cli.main`

- **Evidence:** 65 lines, the longest function in the project. It does four jobs: builds the argument parser, guesses JSON mode before parsing, chooses the command, and reports errors. It also contains the whole of `get` and `render`, while `preview`, `apply` and `init` have their own `cmd_` functions.
- **Why it matters:** each new command makes `main` longer, and `get` and `render` cannot be read or called on their own.
- **Fix:** Extract Method. Move the parser setup to `build_parser`, and `get` and `render` to `cmd_get` and `cmd_render`.
