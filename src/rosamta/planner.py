"""Build the plan: what apply would do with every output on this machine (S07, S09, S13, S15, S23)."""

from dataclasses import dataclass, field
from pathlib import Path

from rosamta import local, manifest, paths, profiles
from rosamta.errors import RosamtaError
from rosamta.module import load_modules
from rosamta.state import StateRecord, digest
from rosamta.templates import find_template

WRITE, UNCHANGED, SKIP, REMOVE, KEEP = "write", "unchanged", "skip", "remove", "keep"
NO_MATCH = "no profile matched this machine; using the default profile only"


@dataclass
class Change:
    output: str
    path: Path
    action: str
    reason: str = ""
    content: str | None = None
    take_over: bool = False      # back up the existing file first (S23)
    requires: list[str] = field(default_factory=list)
    enabled_by: list[str] = field(default_factory=list)
    font: str | None = None      # font family, if the template uses the font module (S24)

    def old_content(self) -> str:
        try:
            return paths.read_bytes(self.path).decode("utf-8", errors="replace")
        except (FileNotFoundError, paths.NotAFolderError):
            return ""


@dataclass
class Plan:
    changes: list[Change]
    messages: list[str]
    settings: local.LocalSettings

    @property
    def left_unapplied(self) -> bool:
        return any(c.action in (SKIP, KEEP) for c in self.changes)


def build_plan(config: Path, overwrite: list[str] | None = None) -> Plan:
    overwrite = overwrite or []
    settings = local.load()
    machine = profiles.Machine(paths.current_os(), settings.host_id, settings.tags)
    modules = load_modules(config)
    outputs = manifest.load_manifest(config)
    manifest.validate(outputs, machine.os, config / "manifest.toml")
    selection = profiles.select_outputs(config, machine, [o.name for o in outputs])
    state = StateRecord.load()

    messages = []
    if not selection.matched:
        messages.append(NO_MATCH)
    changes = []
    planned_paths = set()
    for output in outputs:
        if output.name not in selection.enabled:
            continue
        target = output.target_for(machine.os)
        if target is None:
            messages.append(f"{output.name}: not available on {machine.os}")
            continue
        planned_paths.add(str(target))
        template = find_template(config, output.template)
        content = template.render(modules)
        change = Change(output.name, target, WRITE, content=content, requires=output.requires,
                        enabled_by=selection.enabled[output.name])
        if "font" in template.modules_used():
            change.font = modules["font"].get("family")
        try:
            current = paths.read_bytes(target)
        except (FileNotFoundError, paths.NotAFolderError):
            current = None   # a file in the way of its folder is reported by preflight
        if current is not None:
            _decide_existing(change, current, content, target, output, state, overwrite)
        changes.append(change)

    changes.extend(_plan_old_outputs(state, planned_paths))
    return Plan(changes, messages, settings)


def _decide_existing(change: Change, current: bytes, content: str, target: Path, output: manifest.Output,
                     state: StateRecord, overwrite: list[str]) -> None:
    """Decide what to do with an output whose file already exists, and record it in change."""
    if current == content.encode("utf-8"):
        change.action = UNCHANGED
    elif state.is_drifted(target):
        if output.name in overwrite:
            change.reason = "drifted, overwritten on request"
        else:
            change.action, change.reason = SKIP, "edited by hand since the last apply (drift)"
    elif not state.wrote(target):
        if output.take_over:
            change.take_over, change.reason = True, "existing file is backed up first"
        else:
            change.action, change.reason = SKIP, "file exists and the manifest does not allow taking it over"


def _plan_old_outputs(state: StateRecord, planned_paths: set[str]) -> list[Change]:
    """Plan the files rosamta wrote earlier that are no longer enabled."""
    changes = []
    for path_text, written_hash in state.entries.items():
        if path_text in planned_paths:
            continue
        path = Path(path_text)
        try:
            current = paths.read_bytes(path)
        except (FileNotFoundError, paths.NotAFolderError):
            continue
        except RosamtaError:
            changes.append(Change("(old output)", path, KEEP, "no longer enabled, but rosamta cannot read it, so it is left alone"))
            continue
        if digest(current) == written_hash:
            changes.append(Change("(old output)", path, REMOVE, "no longer enabled"))
        else:
            changes.append(Change("(old output)", path, KEEP, "no longer enabled, but edited by hand"))
    return changes
