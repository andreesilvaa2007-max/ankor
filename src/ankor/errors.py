"""Errors that Ankor reports to the user.

Ankor distinguishes two kinds of failure:

* **expected failures** — something the user can fix (Docker is not running, a
  ``pack.yaml`` is invalid, a command is missing). They are raised as
  :class:`AnkorError`, which carries a clear message and, when possible, a hint on
  how to fix it. The command-line layer turns them into a short message and exit
  code 1, with no Python traceback (ADR-0051);
* **unexpected failures** — bugs. Any other exception propagates normally, so the
  traceback is available for debugging.
"""


class AnkorError(Exception):
    """An expected failure, shown to the user as a message plus an optional hint."""

    def __init__(self, message: str, hint: str | None = None) -> None:
        # Our own `__init__` replaces the one of `Exception`, so it is called
        # explicitly to give it the message: `str(error)` and tracebacks then show
        # just the message. Without it, `AnkorError("text", "hint")` would print
        # as "('text', 'hint')".
        super().__init__(message)
        self.message = message
        self.hint = hint  # e.g. "Start Docker with: sudo systemctl start docker"
