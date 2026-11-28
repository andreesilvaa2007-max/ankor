"""Helpers shared by the commands that work inside an existing project.

``ankor check``, ``ankor run`` and ``ankor shell`` all start the same way: find the
project around the current folder, read its ``.ankor.yaml`` and load its pack.
Pack commands may also contain placeholders such as ``{coverage.lines}``, filled
in from ``.ankor.yaml`` before they run.
"""

import re
from dataclasses import dataclass
from pathlib import Path

from ankor.errors import AnkorError
from ankor.models.pack import Pack
from ankor.models.project_config import ProjectConfig
from ankor.services.config_files import load_yaml_model
from ankor.services.packs import load_pack

CONFIG_FILE = ".ankor.yaml"
PLACEHOLDER = re.compile(r"\{([a-z_.]+)\}")


@dataclass(frozen=True)
class Project:
    """A project found on disk, with its configuration and its pack."""

    path: Path
    config: ProjectConfig
    pack: Pack


def find_project(start: Path) -> Path:
    """Return the nearest folder, from ``start`` upwards, containing ``.ankor.yaml``."""
    folder = start.resolve()
    # `[folder, *folder.parents]` is the folder itself followed by each parent
    # up to the root, e.g. /a/b/c, /a/b, /a, /.
    for candidate in [folder, *folder.parents]:
        if (candidate / CONFIG_FILE).is_file():
            return candidate
    raise AnkorError(
        "This folder is not inside an Ankor project (no .ankor.yaml found).",
        hint="Run the command inside a project created with `ankor new`.",
    )


def open_project(start: Path) -> Project:
    """Find the project around ``start`` and load its configuration and pack.

    ``load_pack`` is looked up through this module when called, so tests can
    replace it with ``monkeypatch.setattr(common, "load_pack", …)``.
    """
    path = find_project(start)
    config = load_yaml_model(path / CONFIG_FILE, ProjectConfig)
    return Project(path=path, config=config, pack=load_pack(config.pack).pack)


def fill_placeholders(command: list[str], config: ProjectConfig) -> list[str]:
    """Replace placeholders such as ``{coverage.lines}`` in a pack command.

    This is how values of ``.ankor.yaml`` reach the commands: the Java pack's
    coverage step passes ``-Dcoverage.lines={coverage.lines}`` to Maven
    (ADR-0035), and its run command names the jar with ``{project.name}``.
    """
    values = {
        "coverage.lines": str(config.coverage.lines),
        "coverage.branches": str(config.coverage.branches),
        "project.name": config.project.name,
        "project.package": config.project.package or "",
    }

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in values:
            raise AnkorError(
                f"Unknown placeholder {{{key}}} in a pack command.",
                hint=f"Available placeholders: {', '.join(sorted(values))}.",
            )
        return values[key]

    return [PLACEHOLDER.sub(replace, word) for word in command]
