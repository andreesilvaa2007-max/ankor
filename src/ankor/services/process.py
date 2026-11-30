"""Run external programs (git, docker, mvn…) and record what happened.

Every external command Ankor runs goes through :func:`run_command`, so that:

* the exact command is logged before it runs (``--verbose`` shows it, and the log
  file always keeps it — ADR-0051);
* a missing program becomes a clear :class:`~ankor.errors.AnkorError` instead of a
  Python ``FileNotFoundError`` traceback;
* the duration is measured, which ``ankor check`` reports per step (ADR-0052).

Commands are always passed as a list of words (``["git", "init"]``) and never
through a shell, so file names with spaces or special characters cannot be
misinterpreted and no shell injection is possible.
"""

import logging
import os
import shlex
import subprocess
import time
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from ankor.errors import AnkorError

# Loggers are named after the module (`ankor.services.process`); they all sit under
# the `ankor` logger configured by `ankor.services.logs`.
logger = logging.getLogger(__name__)

# Exit code reported when a command is stopped by its timeout (as the `timeout` tool does).
TIMED_OUT = 124


@dataclass(frozen=True)
class CommandResult:
    """What happened when an external command ran."""

    command: tuple[str, ...]  # the command exactly as it was run
    returncode: int  # exit code: 0 means success
    stdout: str  # captured standard output ("" when output was not captured)
    stderr: str  # captured standard error ("" when output was not captured)
    duration: float  # wall-clock time in seconds

    @property
    def ok(self) -> bool:
        """Whether the command succeeded (exit code 0)."""
        return self.returncode == 0


def run_command(
    command: Sequence[str],
    *,
    cwd: Path | None = None,
    capture: bool = True,
    env: Mapping[str, str] | None = None,
    input_text: str | None = None,
    timeout: float | None = None,
) -> CommandResult:
    """Run ``command`` and return its result; never raises on a non-zero exit code.

    ``capture=True`` collects the output into the result (for commands whose output
    Ankor reads or reports); ``capture=False`` lets the output go straight to the
    terminal (for interactive commands such as ``ankor shell``). ``env`` adds or
    overrides environment variables for this command only. ``input_text`` is sent
    to the program's standard input (for example a JSON document for ``gh api``).
    ``timeout`` (seconds) stops the program when it runs too long; the result then
    has exit code :data:`TIMED_OUT`.

    Raises :class:`AnkorError` when the program does not exist.
    """
    words = tuple(command)
    # `shlex.join` quotes each word so the logged line can be copied and pasted.
    logger.debug("$ %s%s", shlex.join(words), f"  (in {cwd})" if cwd else "")

    # The child process inherits Ankor's environment plus the requested additions.
    full_env = {**os.environ, **env} if env else None

    start = time.monotonic()
    try:
        # Security note (ruff S603): `words` is a list run without a shell, so no
        # word is ever interpreted by a shell; callers build it from fixed program
        # names and validated configuration.
        completed = subprocess.run(  # noqa: S603
            words,
            cwd=cwd,
            env=full_env,
            capture_output=capture,
            input=input_text,
            text=True,  # decode output as text instead of bytes
            check=False,  # a non-zero exit code is reported in the result, not raised
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as expired:
        # The program was stopped; keep what it printed before that.
        partial = expired.stdout if isinstance(expired.stdout, str) else ""
        logger.debug("timed out after %ss", timeout)
        return CommandResult(
            words, TIMED_OUT, partial, f"timed out after {timeout}s", timeout or 0.0
        )
    except FileNotFoundError as error:
        raise AnkorError(
            f"The program '{words[0]}' was not found.",
            hint=f"Install {words[0]} or check that it is in your PATH (see `ankor doctor`).",
        ) from error
    duration = time.monotonic() - start

    result = CommandResult(
        command=words,
        returncode=completed.returncode,
        stdout=completed.stdout or "",
        stderr=completed.stderr or "",
        duration=duration,
    )
    logger.debug("exit code %d after %.2fs", result.returncode, result.duration)
    if result.stdout:
        logger.debug("stdout:\n%s", result.stdout.rstrip())
    if result.stderr:
        logger.debug("stderr:\n%s", result.stderr.rstrip())
    return result
