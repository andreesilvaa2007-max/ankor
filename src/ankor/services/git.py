"""Git operations Ankor performs on a project (ADR-0016, ADR-0024).

Every operation runs the real ``git`` program through
:func:`~ankor.services.process.run_command`, inside the project folder (``git -C``).
A failing Git command becomes an :class:`~ankor.errors.AnkorError` that shows
Git's own error message, because that message usually says exactly what to fix
(for example "Please tell me who you are").
"""

import re
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.process import CommandResult, run_command


def git(project: Path, *args: str) -> CommandResult:
    """Run ``git -C <project> <args>`` and fail with Git's message if it fails."""
    result = run_command(["git", "-C", str(project), *args])
    if not result.ok:
        raise AnkorError(
            f"git {' '.join(args)} failed:\n{result.stderr.strip() or result.stdout.strip()}",
        )
    return result


def has_identity(project: Path) -> bool:
    """Whether Git knows the author name and email to put on commits.

    ``git config <key>`` exits with code 1 when the key is not set anywhere (in
    the repository, the user's ``~/.gitconfig`` or the system configuration).
    """
    for key in ("user.name", "user.email"):
        if not run_command(["git", "-C", str(project), "config", key]).ok:
            return False
    return True


def git_user_name(project: Path) -> str | None:
    """The author name from Git's configuration (``user.name``), if set."""
    result = run_command(["git", "-C", str(project), "config", "user.name"])
    if not result.ok:
        return None
    return result.stdout.strip() or None


def init_repository(project: Path) -> None:
    """Create a Git repository in ``project`` whose first branch is ``main``.

    ``--initial-branch`` avoids depending on the user's ``init.defaultBranch``
    setting, which may still be ``master`` (ADR-0021 uses ``main``).
    """
    git(project, "init", "--quiet", "--initial-branch=main")


def commit_all(project: Path, message: str) -> str:
    """Stage every file and create a commit; return the new commit's hash.

    Raises :class:`AnkorError` with a hint when Git has no author identity, the
    most common reason for a first commit to fail on a new machine.
    """
    if not has_identity(project):
        raise AnkorError(
            "Git does not know your name and email, so it cannot create the first commit.",
            hint='Run: git config --global user.name "Your Name" && '
            'git config --global user.email "you@example.com"',
        )
    git(project, "add", "--all")
    # `--no-verify` skips the project's own Git hooks for this one commit: they are
    # not installed yet, and the initial files were generated, not written by hand.
    git(project, "commit", "--quiet", "--no-verify", "--message", message)
    return git(project, "rev-parse", "HEAD").stdout.strip()


# GitHub's private commit emails look like `12345678+username@users.noreply.github.com`
# (older accounts: `username@users.noreply.github.com`); the username is captured.
NOREPLY_EMAIL = re.compile(r"^(?:\d+\+)?([A-Za-z0-9-]+)@users\.noreply\.github\.com$")


def github_username(project: Path) -> str | None:
    """Guess the user's GitHub username, or return ``None`` if it cannot be found.

    Two sources are tried, from the cheapest to the slowest:

    1. the Git email, when it is a GitHub ``noreply`` address (no network needed);
    2. the GitHub CLI, when it is installed and logged in (``gh api user``).
    """
    email = run_command(["git", "-C", str(project), "config", "user.email"])
    match = NOREPLY_EMAIL.match(email.stdout.strip()) if email.ok else None
    if match:
        return match.group(1)
    try:
        login = run_command(["gh", "api", "user", "--jq", ".login"])
    except AnkorError:  # `gh` is not installed
        return None
    if not login.ok:  # not logged in, or no network
        return None
    return login.stdout.strip() or None


# Options for every Git command Ankor runs on the host while an agent task is
# active: no hooks and no filesystem monitor, which are the two ways files in
# the project could make Git run a program; and paths taken literally, so a file
# name such as "*" is never read as a pattern (ADR-0081).
SAFE_OPTIONS = [
    "--literal-pathspecs",
    "-c",
    "core.hooksPath=/dev/null",
    "-c",
    "core.fsmonitor=false",
]


def safe_git(project: Path, *args: str, check: bool = True) -> CommandResult:
    """Run ``git`` in ``project`` with hooks and the filesystem monitor disabled."""
    result = run_command(["git", *SAFE_OPTIONS, "-C", str(project), *args])
    if check and not result.ok:
        raise AnkorError(
            f"git {' '.join(args)} failed:\n{result.stderr.strip() or result.stdout.strip()}"
        )
    return result


def current_branch(project: Path) -> str:
    """The name of the checked-out branch."""
    return safe_git(project, "branch", "--show-current").stdout.strip()


def has_changes(project: Path) -> bool:
    """Whether there are uncommitted changes, including new files not ignored by Git."""
    return bool(safe_git(project, "status", "--porcelain").stdout.strip())


def commit_task(project: Path, message: str, trailers: dict[str, str]) -> str | None:
    """Commit every change with ``trailers``; return the commit hash, or None if none.

    Trailers are ``Key: value`` lines at the end of the message, such as
    ``Ankor-Task: <id>`` (ADR-0024); Git adds them with ``--trailer``.
    """
    if not has_changes(project):
        return None
    safe_git(project, "add", "--all")
    words = ["commit", "--quiet", "--no-verify", "--message", message]
    for key, value in trailers.items():
        words += ["--trailer", f"{key}: {value}"]
    safe_git(project, *words)
    return safe_git(project, "rev-parse", "HEAD").stdout.strip()
