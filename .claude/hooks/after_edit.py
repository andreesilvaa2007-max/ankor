"""Claude Code hook (PostToolUse): format and lint every Python file right after it is edited.

Claude Code runs this script after each Edit/Write/MultiEdit tool call and passes a
JSON description of the call on standard input. The script:

1. reads the path of the edited file from that JSON;
2. if it is a Python file, runs `ruff format` (rewrites the formatting) and
   `ruff check --fix` (fixes what can be fixed automatically, reports the rest);
3. exits with code 2 and prints the remaining problems on stderr when ruff still
   reports errors — Claude Code shows that output to the agent, so it fixes them
   immediately instead of discovering them at the end.

Exit code 0 means "nothing to report".
"""

import json
import subprocess
import sys
from pathlib import Path


def main() -> int:
    # The hook input looks like {"tool_name": "Edit", "tool_input": {"file_path": "..."}, ...}.
    event = json.load(sys.stdin)
    file_path = event.get("tool_input", {}).get("file_path", "")
    if not file_path.endswith(".py") or not Path(file_path).exists():
        return 0  # only Python files are checked

    # `uv run` executes ruff from the project's virtual environment (pinned version).
    # Security note (ruff S603/S607): the command is a fixed list without a shell, and
    # `uv` is deliberately looked up in PATH; the only variable part is a file path.
    subprocess.run(  # noqa: S603
        ["uv", "run", "--quiet", "ruff", "format", "--quiet", file_path],  # noqa: S607
        check=False,
    )
    lint = subprocess.run(  # noqa: S603
        ["uv", "run", "--quiet", "ruff", "check", "--fix", "--quiet", file_path],  # noqa: S607
        capture_output=True,
        text=True,
        check=False,
    )
    if lint.returncode != 0:
        print(f"ruff found problems in {file_path}:\n{lint.stdout}{lint.stderr}", file=sys.stderr)
        return 2  # exit code 2 = feed this message back to the agent
    return 0


if __name__ == "__main__":
    sys.exit(main())
