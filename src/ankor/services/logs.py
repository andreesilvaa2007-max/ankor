"""Logging: what Ankor did, for diagnosing problems later (ADR-0051).

Two destinations are configured for the ``ankor`` logger:

* the **terminal** (stderr, through Rich): only warnings by default; everything,
  including each external command and its output, with ``--verbose``. The level
  can also be forced with the ``ANKOR_LOG_LEVEL`` environment variable
  (``DEBUG``, ``INFO``, ``WARNING``, ``ERROR``), which is useful for agents and CI;
* a **log file** per run, always at the most detailed level, in
  ``.ankor/logs/<timestamp>-<command>.log`` inside the project. When something
  fails, the error message can point to this file. Only the most recent
  :data:`MAX_LOG_FILES` files are kept.
"""

import logging
import os
from datetime import UTC, datetime
from pathlib import Path

from rich.logging import RichHandler

from ankor.options import GlobalOptions

MAX_LOG_FILES = 20
LOGGER_NAME = "ankor"
VALID_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def terminal_level(options: GlobalOptions) -> int:
    """Decide how much is logged to the terminal.

    ``ANKOR_LOG_LEVEL`` wins when it holds a valid level name; otherwise
    ``--verbose`` means DEBUG and the default is WARNING.
    """
    forced = os.environ.get("ANKOR_LOG_LEVEL", "").upper()
    if forced in VALID_LEVELS:
        return logging.getLevelNamesMapping()[forced]
    return logging.DEBUG if options.verbose else logging.WARNING


def configure_logging(options: GlobalOptions, *, log_dir: Path | None, command: str) -> Path | None:
    """Set up the ``ankor`` logger for one run; return the log file path, if any.

    ``log_dir`` is ``None`` when there is no project yet (for example before
    ``ankor new`` has created one); then only the terminal handler is used.
    """
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(logging.DEBUG)  # handlers below decide what they keep
    logger.propagate = False  # do not also pass messages to Python's root logger
    for handler in list(logger.handlers):  # start clean if configured before
        logger.removeHandler(handler)
        handler.close()

    terminal = RichHandler(show_time=False, show_path=False, markup=False)
    terminal.setLevel(terminal_level(options))
    logger.addHandler(terminal)

    if log_dir is None:
        return None
    log_dir.mkdir(parents=True, exist_ok=True)
    # UTC timestamp in the file name so files sort in chronological order.
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")
    log_file = log_dir / f"{stamp}-{command}.log"
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    )
    logger.addHandler(file_handler)
    prune_old_logs(log_dir)
    return log_file


def prune_old_logs(log_dir: Path, keep: int = MAX_LOG_FILES) -> None:
    """Delete all but the ``keep`` most recent ``*.log`` files in ``log_dir``."""
    # File names start with a sortable timestamp, so sorting by name sorts by age.
    logs = sorted(log_dir.glob("*.log"))
    for old in logs[:-keep] if keep > 0 else logs:
        old.unlink(missing_ok=True)
