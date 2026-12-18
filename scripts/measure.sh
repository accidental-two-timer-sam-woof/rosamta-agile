#!/usr/bin/env bash
# Coverage and mutation score of the core module (src/rosamta/planner.py),
# measured with the tests in one folder.
#
#   scripts/measure.sh               all tests
#   scripts/measure.sh tests/agent   only the tests an agent drafted
#   scripts/measure.sh tests/human   only the tests a human wrote
#
# Measures the last commit (HEAD), in a temporary copy. Needs uv and git.
# Runs on Linux and macOS; on Windows, run it in WSL.
set -euo pipefail

tests="${1:-tests}"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git -C "$repo" archive HEAD | tar -x -C "$work"
cd "$work"

if ! find "$tests" -name 'test_*.py' 2>/dev/null | grep -q .; then
  echo "$tests: no test files at $(git -C "$repo" rev-parse --short HEAD)"
  exit 0
fi

cat >> pyproject.toml <<TOML

[tool.mutmut]
source_paths = ["src/rosamta/planner.py"]
also_copy = ["src/", "example/"]
pytest_add_cli_args_test_selection = ["$tests"]
TOML

uvrun() { uv run --quiet --no-project --python 3.12 --with coverage==7.18.0 --with pytest==9.2.0 --with mutmut==3.10.0 "$@"; }

echo "Tests: $tests at $(git -C "$repo" rev-parse --short HEAD)"
PYTHONPATH=src uvrun coverage run --branch --source=src/rosamta -m pytest -q "$tests" | tail -1
uvrun coverage report | grep -E '^Name|planner.py|^TOTAL'
uvrun mutmut run > /dev/null 2>&1
uvrun mutmut results --all true | awk '{print $NF}' | sort | uniq -c
