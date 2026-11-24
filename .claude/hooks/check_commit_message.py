"""Claude Code hook (PreToolUse on Bash): block commits whose message breaks Conventional Commits.

Claude Code runs this script before every shell command the agent wants to run.
When the command is a `git commit -m "<message>"`, the script checks the first
line of the message against the Conventional Commits format (ADR-0024) and blocks
the command (exit code 2, reason on stderr) if it does not match.

Commands that are not commits, or whose message cannot be read from the command
line (for example an editor-based commit), are allowed; the CI check still applies.
"""

import json
import re
import shlex
import sys

# type, optional (scope), optional "!" for breaking changes, ": ", then a summary.
PATTERN = re.compile(
    r"^(feat|fix|docs|test|refactor|build|ci|chore|perf|style|revert)(\([\w./-]+\))?!?: \S"
)


def commit_message(command: str) -> str | None:
    """Return the message passed with -m/--message to `git commit`, if any."""
    if "git commit" not in command:
        return None
    try:
        words = shlex.split(command)  # splits the command like the shell would
    except ValueError:
        return None  # unbalanced quotes etc.: let git handle it
    for index, word in enumerate(words):
        if word in ("-m", "--message") and index + 1 < len(words):
            return words[index + 1]
        if (
            word.startswith("-")
            and not word.startswith("--")
            and word.endswith("m")
            and index + 1 < len(words)
        ):
            return words[index + 1]  # combined short flags such as -qm or -am
    return None


def main() -> int:
    event = json.load(sys.stdin)
    command = event.get("tool_input", {}).get("command", "")
    message = commit_message(command)
    if message is None:
        return 0
    first_line = message.splitlines()[0] if message else ""
    if not PATTERN.match(first_line):
        print(
            f'Commit message "{first_line}" does not follow Conventional Commits '
            "(<type>(<scope>): <summary>). See CONTRIBUTING.md.",
            file=sys.stderr,
        )
        return 2  # exit code 2 = block the command and tell the agent why
    return 0


if __name__ == "__main__":
    sys.exit(main())
