"""``ankor run``: build the project's program and run it in its container (ADR-0072).

The pack's ``pack.yaml`` says how (``run.build`` and ``run.command``). The build
runs first with its output captured; if it fails, its errors are shown and the
program is not started. The program then runs attached to the terminal, so it can
print and read input, with the arguments typed after ``--`` appended:

    ankor run -- 12 15 18     →     java -jar target/notas-dev.jar 12 15 18

The exit code is the program's own, so scripts can use ``ankor run`` like the
program itself.
"""

from dataclasses import dataclass
from pathlib import Path

from ankor.commands.check import extract_errors, strip_colours, summary
from ankor.commands.common import fill_placeholders, open_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services import docker
from ankor.services.logs import configure_logging
from ankor.services.output import Output


@dataclass(frozen=True)
class RunRequest:
    """What was typed on the command line."""

    args: tuple[str, ...] = ()
    interactive: bool = True  # whether a person is at the terminal (keyboard attached)
    start: Path = Path()


def run(options: GlobalOptions, request: RunRequest, output: Output | None = None) -> int:
    """Build and run the program; return its exit code (1 if the build fails)."""
    output = output or Output(options)
    try:
        project = open_project(request.start)
        configure_logging(options, log_dir=project.path / ".ankor" / "logs", command="run")
        spec = project.pack.run
        if spec is None:
            raise AnkorError(f"The {project.pack.name} pack does not define how to run a program.")

        if spec.build is not None:
            build = docker.compose_run(project.path, fill_placeholders(spec.build, project.config))
            if not build.ok:
                # The same error reading as `ankor check`: file and line when possible.
                text = strip_colours(build.stdout + build.stderr)
                errors = extract_errors(text)
                output.step(
                    "build",
                    "failed",
                    duration=build.duration,
                    details="" if errors else summary(text),
                    errors=errors,
                )
                output.finish(ok=False)
                return 1
            output.step("build", "ok", duration=build.duration)

        command = [*fill_placeholders(spec.command, project.config), *request.args]
        # capture=False: the program's output goes straight to the terminal.
        result = docker.compose_run(
            project.path, command, capture=False, interactive=request.interactive
        )
    except AnkorError as error:
        output.error(error)
        output.finish(ok=False)
        return 1

    output.finish(ok=result.ok, result={"exit_code": result.returncode})
    return result.returncode
