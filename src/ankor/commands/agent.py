"""``ankor agent login`` and ``ankor agent status`` (ADR-0056).

The agent logs in **inside the project's container**: its credentials are kept
in the project's ``agent-auth`` Docker volume, never in the person's own
``~/.claude``. Logging in once per project is enough; ``ankor task`` reuses it.
"""

from pathlib import Path

from ankor.commands.common import open_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services import docker
from ankor.services.agents import load_adapter
from ankor.services.output import Output


def login(options: GlobalOptions, start: Path = Path(), output: Output | None = None) -> int:
    """Run the agent's interactive login in the project's container."""
    output = output or Output(options)
    try:
        project = open_project(start)
        adapter = load_adapter(project.config.agent.name)
        output.info(f"Logging in to {adapter.description}; follow the instructions below.")
        result = docker.compose_run(project.path, adapter.login, capture=False, interactive=True)
    except AnkorError as error:
        output.error(error)
        output.finish(ok=False)
        return 1
    output.finish(ok=result.ok)
    return result.returncode


def status(options: GlobalOptions, start: Path = Path(), output: Output | None = None) -> int:
    """Show whether the agent is logged in inside the project's container."""
    output = output or Output(options)
    try:
        project = open_project(start)
        adapter = load_adapter(project.config.agent.name)
        result = docker.compose_run(project.path, adapter.status)
    except AnkorError as error:
        output.error(error)
        output.finish(ok=False)
        return 1
    text = (result.stdout or result.stderr).strip()
    output.step("agent login", "ok" if result.ok else "failed", details=text)
    if not result.ok:
        output.info("Log in with `ankor agent login`.")
    output.finish(ok=result.ok, result={"agent": adapter.name, "status": text})
    return 0 if result.ok else 1
