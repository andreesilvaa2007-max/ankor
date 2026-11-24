"""Find and load language packs (ADR-0008, ADR-0070, ADR-0073).

A pack is a folder containing a ``pack.yaml`` and a ``template/`` folder. Ankor looks
for packs in two places, in this order:

1. **bundled packs**, shipped inside the installed package
   (``src/ankor/packs/<name>/``), found with :mod:`importlib.resources` so they are
   located correctly wherever Ankor is installed;
2. **user packs**, in ``~/.config/ankor/packs/<name>/`` (or under
   ``$XDG_CONFIG_HOME`` when that variable is set), so anyone can add a language
   without changing Ankor.

A user pack with the same name as a bundled pack does not replace it: a warning is
logged and the bundled pack is used, so a stray folder cannot silently change what
``ankor new --lang java`` generates.
"""

import logging
import os
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Literal

from ankor.errors import AnkorError
from ankor.models.pack import Pack
from ankor.services.config_files import load_yaml_model

logger = logging.getLogger(__name__)

Origin = Literal["bundled", "user"]


@dataclass(frozen=True)
class PackLocation:
    """Where a pack was found, before its ``pack.yaml`` is read."""

    name: str  # the folder name, which must match `name` inside pack.yaml
    path: Path  # the pack folder
    origin: Origin


@dataclass(frozen=True)
class LoadedPack:
    """A pack whose ``pack.yaml`` was read and validated."""

    pack: Pack
    path: Path
    origin: Origin

    @property
    def template_dir(self) -> Path:
        """The folder whose files ``ankor new`` copies into a new project."""
        return self.path / "template"


def bundled_packs_dir() -> Path:
    """The ``packs`` folder inside the installed ``ankor`` package."""
    # `resources.files("ankor")` points to the installed package, whether it lives in
    # a virtual environment, a `uv tool` environment or the source tree.
    return Path(str(resources.files("ankor") / "packs"))


def user_packs_dir() -> Path:
    """The folder where users can add their own packs."""
    config_home = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(config_home) / "ankor" / "packs"


def _packs_in(folder: Path, origin: Origin) -> list[PackLocation]:
    """Every subfolder of ``folder`` that contains a ``pack.yaml``."""
    if not folder.is_dir():
        return []
    return [
        PackLocation(name=child.name, path=child, origin=origin)
        for child in sorted(folder.iterdir())
        if (child / "pack.yaml").is_file()
    ]


def discover_packs(
    bundled: Path | None = None, user: Path | None = None
) -> dict[str, PackLocation]:
    """Find all available packs, bundled ones first.

    ``bundled`` and ``user`` default to the real locations; tests pass temporary
    folders instead.
    """
    found: dict[str, PackLocation] = {}
    for location in _packs_in(bundled or bundled_packs_dir(), "bundled"):
        found[location.name] = location
    for location in _packs_in(user or user_packs_dir(), "user"):
        if location.name in found:
            logger.warning(
                "Ignoring user pack '%s' at %s: a bundled pack has the same name.",
                location.name,
                location.path,
            )
            continue
        found[location.name] = location
    return found


def load_pack(name: str, *, bundled: Path | None = None, user: Path | None = None) -> LoadedPack:
    """Find the pack called ``name`` and validate its ``pack.yaml``.

    Raises :class:`AnkorError` when no such pack exists, when its ``pack.yaml`` is
    invalid, or when the name inside the file differs from the folder name.
    """
    available = discover_packs(bundled, user)
    location = available.get(name)
    if location is None:
        names = ", ".join(sorted(available)) or "none"
        raise AnkorError(f"Unknown pack '{name}'.", hint=f"Available packs: {names}.")

    pack = load_yaml_model(location.path / "pack.yaml", Pack)
    if pack.name != location.name:
        raise AnkorError(
            f"The pack in {location.path} is called '{pack.name}' in pack.yaml.",
            hint=f"Rename the folder or set `name: {location.name}` so they match.",
        )
    return LoadedPack(pack=pack, path=location.path, origin=location.origin)
