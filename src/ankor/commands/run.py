"""``ankor run``: build and run the project's program inside its container (ADR-0072).

How it will work once implemented:

1. read ``.ankor.yaml`` to find the project's pack (for example, Java);
2. read the pack's ``pack.yaml`` to find its run command (for example,
   ``java -jar target/notas.jar``);
3. ask the Docker service to execute that command, followed by ``args``, with
   ``docker compose run --rm app …`` (ADR-0020);
4. return the program's exit code, so ``ankor run`` succeeds or fails exactly like
   the program itself.
"""

from ankor.options import GlobalOptions


def run(options: GlobalOptions, args: tuple[str, ...]) -> int:
    """Run the project's program with ``args`` and return its exit code.

    ``options`` carries ``--json``, ``--verbose`` and ``--debug``; ``args`` are the
    words typed after ``--`` (for example ``("12", "15", "18")``).
    """
    # Not implemented yet: this needs the Docker service (`services/docker.py`).
    # `ankor.cli.main` turns this exception into a short "Not implemented yet"
    # message instead of a traceback.
    raise NotImplementedError("`ankor run` will be implemented with the Docker service")
