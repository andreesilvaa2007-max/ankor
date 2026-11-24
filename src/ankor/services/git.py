"""Git operations Ankor performs on a project (ADR-0016, ADR-0024).

Every operation runs the real ``git`` program through
:func:`~ankor.services.process.run_command`, inside the project folder (``git -C``).
A failing Git command becomes an :class:`~ankor.errors.AnkorError` that shows
Git's own error message, because that message usually says exactly what to fix
(for example "Please tell me who you are").
"""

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
