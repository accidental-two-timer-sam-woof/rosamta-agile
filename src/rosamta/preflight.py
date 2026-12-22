"""Checks that run before anything is written (S10, S24)."""

import os
import re
import shutil
from pathlib import Path

from rosamta import paths
from rosamta.planner import REMOVE, WRITE, Plan
from rosamta.state import StateRecord

FONT_SUFFIXES = (".ttf", ".otf", ".ttc", ".otc", ".dfont")


def _writable(path: Path) -> bool:
    folder = path.parent
    while not folder.exists():
        folder = folder.parent
    return folder.is_dir() and os.access(folder, os.W_OK | os.X_OK)


def _font_key(name: str) -> str:
    return re.sub(r"[\s_-]", "", name).lower()


def _font_installed(family: str) -> bool:
    """Look for a font file named after the family in the user's font folder and its subfolders."""
    folder = paths.home() / ("Library/Fonts" if paths.current_os() == "macos" else ".local/share/fonts")
    return any(name.lower().endswith(FONT_SUFFIXES) and _font_key(family) in _font_key(name)
               for _, _, names in os.walk(folder) for name in names)


def check(plan: Plan) -> tuple[list[tuple[Path, str]], list[str]]:
    """Return (problems, warnings). Any problem stops apply before it writes.

    Each problem is (path of the output that cannot be written, message).
    """
    problems, warnings = [], []
    for change in plan.changes:
        if change.action in (WRITE, REMOVE) and not _writable(change.path):
            problems.append((change.path, f"{change.output}: cannot write to {change.path.parent}"))
        for program in change.requires:
            if shutil.which(program) is None:
                warnings.append(f"{change.output}: needs {program}, which is not installed (rosamta will not install it)")
    family = next((c.font for c in plan.changes if c.font), None)
    if family and paths.current_os() != "windows" and not _font_installed(str(family)):
        users = ", ".join(c.output for c in plan.changes if c.font)
        warnings.append(f"{users}: needs the font {family}, which is not installed (rosamta will not install it)")
    # Apply records what it wrote at the end; check now so it never writes outputs it cannot record.
    # An existing state.json is rewritten in place, so only a new one needs a writable folder.
    state_file = StateRecord.file()
    if state_file.exists():
        if not os.access(state_file, os.W_OK):
            problems.append((state_file, f"state record: cannot write to {state_file}"))
    elif not _writable(state_file):
        problems.append((state_file, f"state record: cannot write to {state_file.parent}"))
    return problems, warnings
