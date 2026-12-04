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
from dataclasses import dataclass
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.host_user import compose_environment
from ankor.services.process import TIMED_OUT, CommandResult, run_command

SERVICE = "app"  # the service name in the generated compose.yaml
# Only this file is read: no override files (see `compose_run`).
COMPOSE = ["docker", "compose", "-f", "compose.yaml"]

# Each text below is the START of a line Docker prints (see `mentions`).
# Text Docker prints when its background service (the daemon) is not running.
# Docker 28 and later say "failed to connect to the docker API at …; check if the
# path is correct and if the daemon is running".
DAEMON_DOWN = ("Cannot connect to the Docker daemon", "failed to connect to the docker API at")
# Text Docker prints when the Compose plugin is missing: `docker` does not know
# the `compose` command, so it complains about it or about the first option it
# meets (`-f`). Ubuntu's `docker.io` package, for example, comes without it.
COMPOSE_MISSING = (
    "unknown shorthand flag: 'f' in -f",
    "docker: unknown command: docker compose",
    "docker: 'compose' is not a docker command",
)
# Text Docker prints when the user may not use it (not in the `docker` group).
# Older Docker versions start the message with "Got".
NO_PERMISSION = (
    "permission denied while trying to connect to the docker",
    "got permission denied while trying to connect to the docker",
)
# Text Docker prints when it cannot see the project folder it must mount
# (compose.yaml asks it not to create an empty one instead).
FOLDER_INVISIBLE = (
    'error response from daemon: invalid mount config for type "bind": '
    "bind source path does not exist",
)


def mentions(stderr: str, texts: tuple[str, ...]) -> bool:
    """Whether a line of ``stderr`` starts with one of ``texts`` (case ignored).

    Docker prints its own errors at the start of a line, and Compose sometimes
    wraps them in context: ``unable to get image 'x': Cannot connect to the
    Docker daemon …``. So a text also counts right after a ``": "`` separator.
    Requiring one of those two places, rather than the text anywhere, makes it
    less likely that output of the command run inside the container (which
    shares stderr) is taken for a Docker error.
    """
    prefixes = [text.lower() for text in texts]
    for line in stderr.lower().splitlines():
        line = line.strip()
        # Every position where a message may start: 0, then right after each ": ".
        # `startswith(prefix, position)` checks in place, without copying the line,
        # so a long line with many separators stays cheap.
        position = 0
        while position >= 0:
            if any(line.startswith(prefix, position) for prefix in prefixes):
                return True
            separator = line.find(": ", position)
            position = separator + 2 if separator >= 0 else -1
    return False


@dataclass(frozen=True)
class ServerStatus:
    """Whether this user can talk to the Docker daemon (``state``) and its version."""

    state: str  # "running", "no-permission" or "down"
    version: str = ""


def server_status() -> ServerStatus:
    """Ask the Docker daemon for its version, as ``ankor doctor`` reports it.

    The same messages as :func:`check_failure` decide why it failed, so
    ``ankor doctor`` and the other commands give the same diagnosis.
    """
    result = run_command(["docker", "version", "--format", "{{.Server.Version}}"])
    version = result.stdout.strip()
    if result.ok and version:
        return ServerStatus("running", version)
    if mentions(result.stderr, NO_PERMISSION):
        return ServerStatus("no-permission")
    return ServerStatus("down")


def check_failure(result: CommandResult) -> None:
    """Turn a failure caused by Docker itself into an :class:`AnkorError` with a fix.

    Failures of the command inside the container are left to the caller. The
    container's own stderr is mixed with Docker's, so a command that prints one of
    these messages at the start of a line would be mistaken for a Docker error.
    Commands run with ``capture=False`` (``ankor shell``, ``ankor agent login``)
    show Docker's message as it is.
    """
    if result.ok:
        return
    if mentions(result.stderr, DAEMON_DOWN):
        raise AnkorError(
            "Docker is installed but not running.",
            hint="Start it (on Linux: sudo systemctl start docker) and try again.",
        )
    if mentions(result.stderr, COMPOSE_MISSING):
        raise AnkorError(
            "Docker Compose is not installed (`docker compose` does not exist).",
            hint="Install the Compose plugin: on Ubuntu `sudo apt install docker-compose-v2`; "
            "Debian 12 has no such package, so install Docker from Docker's own packages "
            "(https://docs.docker.com/engine/install/debian/), which include "
            "`docker-compose-plugin`. Check it with `docker compose version`.",
        )
    if mentions(result.stderr, NO_PERMISSION):
        raise AnkorError(
            "Docker refused the request: this user may not use Docker.",
            hint="Add yourself to the docker group (`sudo usermod -aG docker $USER`), then "
            "log out and back in. Do not run ankor with sudo.",
        )
    if mentions(result.stderr, FOLDER_INVISIBLE):
        raise AnkorError(
            "Docker cannot see the project folder, so it cannot mount it in the container.",
            hint="Docker installed with snap only sees non-hidden folders in your home "
            "(not /tmp or other disks); Docker Desktop only sees the folders listed in "
            "Settings → Resources → File sharing. Move the project into your home folder, "
            "share the folder, or install Docker from your distribution's packages.",
        )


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
    Raises :class:`AnkorError` when Docker is not running or Compose is missing.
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
    check_failure(result)
    return result


def compose_build(project: Path) -> CommandResult:
    """Build the project's image (``docker compose build``), with the caller's ids.

    ``ankor new`` builds it once at the end, so the first ``ankor check`` or
    ``ankor run`` does not have to wait for it.
    """
    words = [*COMPOSE, "--progress", "quiet", "build", SERVICE]
    result = run_command(words, cwd=project, env=compose_environment())
    check_failure(result)
    return result
