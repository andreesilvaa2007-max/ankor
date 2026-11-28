"""Install a generated project's Git hooks with pre-commit (ADR-0016, ADR-0043).

pre-commit is a dependency of Ankor, so it is installed together with it and
nobody has to install it separately. It is run as ``python -m pre_commit`` with
the Python that runs Ankor (``sys.executable``), because ``uv tool install ankor``
only puts the ``ankor`` command on the PATH, not ``pre-commit``.

``pre-commit install`` writes small scripts into ``.git/hooks/`` that remember
which Python to use, so the hooks keep working in later commits and pushes.
"""

import sys
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.process import run_command


def install_hooks(project: Path) -> None:
    """Install the hooks listed in ``<project>/.pre-commit-config.yaml``."""
    result = run_command([sys.executable, "-m", "pre_commit", "install"], cwd=project)
    if not result.ok:
        raise AnkorError(
            f"Could not install the Git hooks:\n{result.stderr.strip() or result.stdout.strip()}",
            hint="Install them later with `pre-commit install` in the project folder.",
        )
