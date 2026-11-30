"""Detect and undo changes the task agent made to protected files (ADR-0081).

The agent's permission rules are not a security boundary: through the build
tool it can write any file under ``/workspace``. Some files would then run code
on the host, or change what the container can see: Compose files and ``.env``,
Git hooks and configuration, the agent's own settings… So, around each attempt:

1. :func:`snapshot` saves the **contents** of every protected file (links,
   special files and oversized files are described instead, see
   :func:`read_safely`);
2. after the attempt, :func:`restore` puts every protected file back exactly as
   it was, removes protected files that appeared (for example
   ``compose.override.yaml``) and removes symbolic links on protected paths, so
   nothing is ever written through a link to a place outside the project;
3. it then takes a new snapshot and, if anything still differs, raises an error:
   the task stops without pushing or opening a pull request (fail closed).

Files are restored from the saved contents, not with ``git checkout``, so no
path is ever interpreted as a Git pattern, and untracked files such as ``.env``
are restored too. ``ankor task`` calls :func:`restore` before it runs anything
else on the host.
"""

import os
import stat
from dataclasses import dataclass
from fnmatch import fnmatch
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.agent_settings import PROTECTED

# Inside .git only these can run code; the rest (objects, refs) is read-only in
# the agent's container anyway.
GIT_PATTERNS = [".git/config", ".git/hooks/*"]
# Written by Ankor itself on the host, during or between attempts.
WRITTEN_BY_ANKOR = [".ankor/tasks/*", ".ankor/logs/*", ".ankor/agent-settings.json"]
# Exact folders (relative to the project) that are never protected: build
# output and Git's object store. Only these exact paths are skipped.
SKIPPED = {"target", ".git/objects"}
# Protected files are small configuration files. A larger one is never read
# (a huge or sparse file would take forever to read or hash): it is removed if
# it is new, and the task stops if it cannot be put back (see `restore`).
MAX_SIZE = 1024 * 1024  # 1 MB
OVERSIZE = "oversize:"


@dataclass(frozen=True)
class Snapshot:
    """The protected files of a project at one moment: path → contents or description."""

    files: dict[str, bytes | str]


def is_protected(relative: str) -> bool:
    """Whether a path (relative, with ``/``) is one the agent may not change."""
    if any(fnmatch(relative, pattern) for pattern in WRITTEN_BY_ANKOR):
        return False
    if relative == ".git" or relative.startswith(".git/"):
        return any(fnmatch(relative, pattern) for pattern in GIT_PATTERNS)
    for pattern in PROTECTED:
        if pattern.endswith("/**"):
            folder = pattern[:-3]
            if relative == folder or relative.startswith(folder + "/"):
                return True
        elif fnmatch(relative, pattern):
            return True
    return False


def snapshot(project: Path) -> Snapshot:
    """Save the contents of every protected file; note protected symbolic links."""
    files: dict[str, bytes | str] = {}
    for folder, dirs, names in os.walk(project):  # does not follow links into folders
        here = Path(folder)
        keep = []
        for name in dirs:
            relative = (here / name).relative_to(project).as_posix()
            if relative in SKIPPED:
                continue
            if (here / name).is_symlink():  # a link to a folder: never walked into
                if is_protected(relative) or is_protected(relative + "/x"):
                    files[relative] = read_safely(here / name)
                continue
            keep.append(name)
        dirs[:] = keep  # tells os.walk which folders to visit next
        for name in names:
            path = here / name
            relative = path.relative_to(project).as_posix()
            if not is_protected(relative):
                continue
            files[relative] = read_safely(path)
    return Snapshot(files)


def read_safely(path: Path) -> bytes | str:
    """What is saved for one protected path, without ever blocking or following a link.

    * a regular file up to :data:`MAX_SIZE`: its contents (bytes), so it can be
      written back;
    * a larger regular file: ``"oversize:<size>:<inode>:<mtime>"``, without
      reading it (a huge or sparse file would take forever);
    * a symbolic link: ``"link:<target>"``;
    * anything else (a pipe, a socket, a device): ``"special:<type>:<inode>"``.
      Reading a pipe would block forever, so these are never opened.

    ``os.lstat`` describes the path itself, not what a link points to.
    """
    info = os.lstat(path)
    if stat.S_ISLNK(info.st_mode):
        return f"link:{os.readlink(path)}"
    if not stat.S_ISREG(info.st_mode):
        return f"special:{stat.S_IFMT(info.st_mode)}:{info.st_ino}"
    if info.st_size > MAX_SIZE:
        return f"{OVERSIZE}{info.st_size}:{info.st_ino}:{info.st_mtime_ns}"
    return path.read_bytes()


def oversized(snapshot_: Snapshot) -> list[str]:
    """Protected paths holding a file too large to keep (see :func:`read_safely`)."""
    return sorted(
        path
        for path, value in snapshot_.files.items()
        if isinstance(value, str) and value.startswith(OVERSIZE)
    )


def restore(project: Path, before: Snapshot) -> list[str]:
    """Undo every change to protected files since ``before``; return the paths undone.

    Every path is handled before anything is reported, so one file that cannot be
    put back never leaves the others changed. Raises :class:`AnkorError` at the
    end, naming the paths, when something could not be put back exactly (for
    example a file too large to keep): the task must then stop.
    """
    after = snapshot(project)
    changed = sorted(
        path
        for path in set(before.files) | set(after.files)
        if before.files.get(path) != after.files.get(path)
    )
    for relative in changed:
        remove_links_on_the_way(project, relative)
        path = project / relative
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            path.unlink()  # a link, a pipe, a new or oversized file, or one to rewrite
        saved = before.files.get(relative)
        if isinstance(saved, bytes):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(saved)

    final = snapshot(project)
    unrestored = sorted(
        path
        for path in set(before.files) | set(final.files)
        if before.files.get(path) != final.files.get(path)
    )
    # An oversized file cannot be compared reliably, so it is never trusted.
    unrestored = sorted(set(unrestored) | set(oversized(final)))
    if unrestored:
        raise AnkorError(
            "Protected files could not be restored: " + ", ".join(unrestored) + ".",
            hint="Check them by hand before using the project; nothing was pushed.",
        )
    return changed


def remove_links_on_the_way(project: Path, relative: str) -> None:
    """Replace every symbolic link among the parent folders of ``relative`` by a folder.

    Without this, writing ``.devcontainer/devcontainer.json`` after the agent
    turned ``.devcontainer`` into a link would write wherever the link points.
    """
    current = project
    for part in Path(relative).parts[:-1]:
        current = current / part
        if current.is_symlink():
            current.unlink()
            current.mkdir()
