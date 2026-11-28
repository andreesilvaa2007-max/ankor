"""``ankor shell``: open a shell inside the project's container (ADR-0072).

It is the same container ``ankor check`` and the agent use, so commands typed
there (``./mvnw test``, ``java -version``…) behave exactly as in the checks. The
shell ends with ``exit``; files changed in ``/workspace`` are the project's files,
and anything else is lost when the container is removed.
"""

from pathlib import Path

from ankor.commands.common import find_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services import docker
from ankor.services.output import Output

SHELL = ["bash"]


def run(options: GlobalOptions, start: Path = Path(), output: Output | None = None) -> int:
    """Open the shell; return its exit code."""
    output = output or Output(options)
    try:
        project = find_project(start)
        result = docker.compose_run(project, SHELL, capture=False, interactive=True)
    except AnkorError as error:
        output.error(error)
        output.finish(ok=False)
        return 1
    return result.returncode
