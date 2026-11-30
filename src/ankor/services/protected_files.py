"""Detect and undo changes the task agent made to protected files (ADR-0081).

The agent's permission rules are not a security boundary: through the build
tool it can write any file under ``/workspace``. Some files would then run code
on the host, or change what the container can see: Compose files and ``.env``,
Git hooks and configuration, the agent's own settings… So, around each attempt:

1. :func:`fingerprint` records a SHA-256 hash of every protected file;
2. after the attempt, :func:`restore` compares, puts back every protected file
   that changed or was deleted (from Git) and removes every protected file that
   appeared (for example ``compose.override.yaml``), and returns their names.

``ankor task`` calls :func:`restore` before it runs anything else on the host.
"""

import hashlib
import os
from fnmatch import fnmatch
from pathlib import Path

from ankor.services.agent_settings import PROTECTED
from ankor.services.git import safe_git

# Inside .git only these can run code; the rest (objects, refs) is read-only in
# the agent's container anyway.
GIT_PATTERNS = [".git/config", ".git/hooks/*"]
# Written by Ankor itself on the host, during or between attempts.
WRITTEN_BY_ANKOR = [".ankor/tasks/*", ".ankor/logs/*", ".ankor/agent-settings.json"]
# Build output and caches: large and never protected.
SKIPPED_DIRS = {"target", "node_modules", ".gradle"}


def is_protected(relative: str) -> bool:
    """Whether a path (relative, with ``/``) is one the agent may not change."""
    if any(fnmatch(relative, pattern) for pattern in WRITTEN_BY_ANKOR):
        return False
    if relative.startswith(".git/"):
        return any(fnmatch(relative, pattern) for pattern in GIT_PATTERNS)
    for pattern in PROTECTED:
        if pattern.endswith("/**"):
            if relative.startswith(pattern[:-2]):  # "dir/**" → anything under "dir/"
                return True
        elif fnmatch(relative, pattern):
            return True
    return False


def fingerprint(project: Path) -> dict[str, str]:
    """``{relative path: SHA-256}`` of every protected file in the project."""
    hashes: dict[str, str] = {}
    for folder, dirs, files in os.walk(project):
        # Changing `dirs` in place tells os.walk not to go into those folders.
        dirs[:] = [d for d in dirs if d not in SKIPPED_DIRS and d != "objects"]
        for name in files:
            path = Path(folder) / name
            relative = path.relative_to(project).as_posix()
            if is_protected(relative) and path.is_file():
                hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes


def restore(project: Path, before: dict[str, str]) -> list[str]:
    """Undo changes to protected files since ``before``; return the paths undone."""
    after = fingerprint(project)
    undone: list[str] = []
    for relative in sorted(set(before) | set(after)):
        if before.get(relative) == after.get(relative):
            continue
        undone.append(relative)
        path = project / relative
        tracked = safe_git(project, "ls-files", "--error-unmatch", relative, check=False).ok
        if tracked:
            safe_git(project, "checkout", "--", relative)  # the committed version
        elif relative not in before:
            path.unlink(missing_ok=True)  # a new file the agent created
        # An untracked file that existed before (such as .env or a Git hook) is
        # rewritten by the caller when it matters; here it is reported.
    return undone
