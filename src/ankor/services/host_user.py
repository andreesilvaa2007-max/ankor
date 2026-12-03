"""Give the project container the user and group ids of whoever runs Ankor.

Files the container writes in the mounted project folder are owned by the
numeric user id of the process inside the container. The generated
``Dockerfile`` creates its ``dev`` user with the ids passed as ``ANKOR_UID`` and
``ANKOR_GID`` (through ``compose.yaml``), so those ids must be the ones of the
person using the project, whoever that is. Two mechanisms make sure of it:

* every ``docker compose`` command Ankor runs gets the variables from
  :func:`compose_environment` (they are read from the running process, so they
  are always right for the current user);
* :func:`write_ids_to_env_file` also records them in the project's ``.env``, a
  per-machine file ignored by Git that Docker Compose reads by itself. Running
  ``docker compose`` by hand therefore uses the right ids too.

On Windows there are no numeric user ids (``os.getuid`` does not exist) and
Docker Desktop handles file ownership itself, so both functions do nothing there.
"""

import os
import re
from pathlib import Path

ENV_FILE = ".env"
UID_VARIABLE = "ANKOR_UID"
GID_VARIABLE = "ANKOR_GID"


def host_ids() -> dict[str, str] | None:
    """The current user's ids as Compose variables, or ``None`` on Windows."""
    # `hasattr` checks whether the `os` module has this function on this system.
    if not hasattr(os, "getuid"):
        return None
    return {UID_VARIABLE: str(os.getuid()), GID_VARIABLE: str(os.getgid())}


def running_as_root() -> bool:
    """Whether Ankor runs as the root user (for example through ``sudo``).

    The project's container user takes the caller's ids, and id 0 already
    belongs to root in the image, so the image cannot be built; files would also
    end up owned by root.
    """
    return hasattr(os, "geteuid") and os.geteuid() == 0


def compose_environment() -> dict[str, str]:
    """Extra environment variables for ``docker compose`` commands."""
    return host_ids() or {}


def write_ids_to_env_file(project: Path) -> bool:
    """Set ``ANKOR_UID`` and ``ANKOR_GID`` in ``<project>/.env``; return whether it wrote.

    Other lines of the file (such as an agent token) are kept unchanged and in
    order; existing values of the two variables are replaced, so the file always
    holds the ids of the latest user.
    """
    ids = host_ids()
    if ids is None:
        return False
    path = project / ENV_FILE
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    # Drop old values of the two variables ("ANKOR_UID=..." at the start of a line).
    pattern = re.compile(rf"^\s*({UID_VARIABLE}|{GID_VARIABLE})\s*=")
    kept = [line for line in lines if not pattern.match(line)]
    if not kept:
        kept = ["# Per-machine settings for Docker Compose; ignored by Git (see .gitignore)."]
    new_lines = [*kept, *(f"{name}={value}" for name, value in ids.items())]
    path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    return True
