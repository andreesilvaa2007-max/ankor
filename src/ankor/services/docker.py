"""Run commands inside a project's container with Docker Compose (ADR-0017, ADR-0020).

Every command Ankor runs in a project (``ankor check`` steps, ``ankor run``,
``ankor shell``) goes through :func:`compose_run`, which runs::

    docker compose run --rm app <command>

in the project folder. ``app`` is the service defined in the project's
``compose.yaml``; ``--rm`` deletes the container when the command ends (the
project folder and the named volumes stay). Docker Compose builds the image
first if it does not exist yet, so the first run of a project takes longer.

The user and group ids of whoever runs Ankor are always passed (see
:mod:`ankor.services.host_user`), so files the container writes belong to them.
"""

from collections.abc import Mapping, Sequence
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.host_user import compose_environment
from ankor.services.process import TIMED_OUT, CommandResult, run_command

SERVICE = "app"  # the service name in the generated compose.yaml
# Only this file is read: no override files (see `compose_run`).
COMPOSE = ["docker", "compose", "-f", "compose.yaml"]

# Text Docker prints when its background service (the daemon) is not running.
DAEMON_DOWN = ("Cannot connect to the Docker daemon", "Is the docker daemon running")


def compose_run(
    project: Path,
    command: Sequence[str],
    *,
    capture: bool = True,
    interactive: bool = False,
    container_env: Mapping[str, str] | None = None,
    name: str | None = None,
    timeout: float | None = None,
    volumes: Sequence[str] = (),
) -> CommandResult:
    """Run ``command`` in the project's container and return the result.

    ``capture=True`` collects the output (for ``ankor check``); ``capture=False``
    shows it live in the terminal (for ``ankor run``). ``interactive=True`` keeps
    the keyboard connected, for ``ankor shell``. ``container_env`` sets
    environment variables inside the container (``-e``); ``name`` names the
    container, so it can be removed if ``timeout`` (seconds) stops the command.
    ``volumes`` adds bind mounts (``-v host:container[:ro]``), for example the
    project's ``.git`` read-only for the task agent (ADR-0081).
    Raises :class:`AnkorError` when Docker is missing or not running.
    """
    # `-f compose.yaml` names the file explicitly, so Compose never merges an
    # override file such as compose.override.yaml that someone else wrote
    # (ADR-0081). `--progress quiet` hides Compose's own messages
    # ("Container … Creating"), so the output is only the command's.
    words = [*COMPOSE, "--progress", "quiet", "run", "--rm"]
    if not interactive:
        # Without a terminal attached, Compose must not try to allocate one
        # (`-T`), or the command fails in CI and in captured runs.
        words.append("-T")
    for key, value in (container_env or {}).items():
        words += ["-e", f"{key}={value}"]  # each variable reaches the container
    for volume in volumes:
        words += ["--volume", volume]
    if name is not None:
        words += ["--name", name]
    words += [SERVICE, *command]

    result = run_command(
        words, cwd=project, capture=capture, env=compose_environment(), timeout=timeout
    )
    if result.returncode == TIMED_OUT and name is not None:
        # Stopping `docker compose` does not always stop the container; remove it.
        run_command(["docker", "rm", "--force", name])
    if not result.ok and any(text in result.stderr for text in DAEMON_DOWN):
        raise AnkorError(
            "Docker is installed but not running.",
            hint="Start it (on Linux: sudo systemctl start docker) and try again.",
        )
    return result


def compose_build(project: Path) -> CommandResult:
    """Build the project's image (``docker compose build``), with the caller's ids.

    ``ankor new`` builds it once at the end, so the first ``ankor check`` or
    ``ankor run`` does not have to wait for it.
    """
    words = [*COMPOSE, "--progress", "quiet", "build", SERVICE]
    result = run_command(words, cwd=project, env=compose_environment())
    if not result.ok and any(text in result.stderr for text in DAEMON_DOWN):
        raise AnkorError(
            "Docker is installed but not running.",
            hint="Start it (on Linux: sudo systemctl start docker) and try again.",
        )
    return result
