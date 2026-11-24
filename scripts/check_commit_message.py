"""Git ``commit-msg`` hook: reject commit messages that break Conventional Commits.

Git runs this script (through pre-commit, see ``.pre-commit-config.yaml``) after the
message is written and before the commit is created, passing the path of a file
that holds the message. A non-zero exit code cancels the commit (ADR-0024, ADR-0079).

Unlike the Claude Code hook in ``.claude/hooks/``, which only sees ``git commit -m``
commands typed by an agent, this check applies to every commit made by anyone, with
any editor or tool.
"""

import re
import sys
from pathlib import Path

# type, optional (scope), optional "!" for breaking changes, ": ", then a summary.
PATTERN = re.compile(
    r"^(feat|fix|docs|test|refactor|build|ci|chore|perf|style|revert)(\([\w./-]+\))?!?: \S"
)

# Messages Git writes itself (merges, reverts) and markers for commits that
# `git rebase --autosquash` folds into another commit. They are accepted as they are.
GIT_GENERATED = re.compile(r"^(Merge |Revert \"|fixup! |squash! |amend! )")


def first_line(message: str) -> str:
    """The summary line: the first line that is not empty or a Git comment (``#``)."""
    for line in message.splitlines():
        if line.strip() and not line.startswith("#"):
            return line
    return ""


def is_valid(message: str) -> bool:
    """Whether the commit message follows Conventional Commits or was written by Git."""
    summary = first_line(message)
    return bool(PATTERN.match(summary) or GIT_GENERATED.match(summary))


def main(argv: list[str]) -> int:
    """Check the message file given by Git; return the exit code."""
    if len(argv) != 2:
        print("usage: check_commit_message.py <commit message file>", file=sys.stderr)
        return 2
    message = Path(argv[1]).read_text(encoding="utf-8")
    if is_valid(message):
        return 0
    print(
        f'Commit message "{first_line(message)}" does not follow Conventional Commits.\n'
        "Expected: <type>(<scope>): <summary>, for example\n"
        '  "feat(check): report the duration of each step"\n'
        "Types: feat, fix, docs, test, refactor, build, ci, chore, perf, style, revert.\n"
        "See CONTRIBUTING.md.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
