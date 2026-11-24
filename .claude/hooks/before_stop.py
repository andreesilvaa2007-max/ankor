"""Claude Code hook (Stop): the agent may only finish when every check passes.

Claude Code runs this script when the agent is about to end its turn. It runs the
same checks as CI (ruff, mypy, pytest) — the repository's definition of done.
If any check fails, the script exits with code 2 and explains why on stderr:
Claude Code then keeps the agent working instead of letting it stop.

To avoid an endless loop, when Claude Code reports that the agent is already
continuing because of this hook (`stop_hook_active`), the script lets it stop;
the failure was already reported once and must be addressed or explained.
"""

import json
import subprocess
import sys

# (name shown in messages, command) — run from the repository root.
CHECKS = [
    ("formatting", ["uv", "run", "--quiet", "ruff", "format", "--check", "."]),
    ("lint", ["uv", "run", "--quiet", "ruff", "check", "."]),
    ("types", ["uv", "run", "--quiet", "mypy"]),
    ("tests", ["uv", "run", "--quiet", "pytest", "-q"]),
]


def main() -> int:
    event = json.load(sys.stdin)
    if event.get("stop_hook_active"):
        return 0  # already asked to continue once; do not block forever

    failures = []
    for name, command in CHECKS:
        # Security note (ruff S603): the commands are the fixed lists in CHECKS, run
        # without a shell; nothing comes from user input.
        result = subprocess.run(command, capture_output=True, text=True, check=False)  # noqa: S603
        if result.returncode != 0:
            # Keep only the end of the output: it contains the summary of the failure.
            tail = "\n".join((result.stdout + result.stderr).strip().splitlines()[-15:])
            failures.append(f"✗ {name}:\n{tail}")

    if failures:
        print("The checks must pass before finishing:\n\n" + "\n\n".join(failures), file=sys.stderr)
        return 2  # exit code 2 = do not stop; show this to the agent
    return 0


if __name__ == "__main__":
    sys.exit(main())
