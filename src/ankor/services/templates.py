"""Turn a pack's ``template/`` folder into the files of a new project (ADR-0009).

The template folder mirrors the project that will be generated. For each file:

* a name ending in ``.j2`` is a **Jinja2 template**: it is rendered with the
  project's values (name, package, chosen tools…) and written without the ``.j2``
  suffix, so ``pom.xml.j2`` becomes ``pom.xml``;
* any other file is **copied byte for byte**, keeping its permissions (the Maven
  Wrapper script ``mvnw`` must stay executable);
* a file listed in the pack's ``copy_only`` is copied even if it ends in ``.j2``.
  This is for files that are templates *of the generated project*, such as
  ``.ankor/prompts/task.md.j2``, which ``ankor task`` fills in later.

Folder and file *names* may also contain Jinja2 expressions. This is how the Java
package becomes folders: ``src/main/java/{{ package_path }}/Main.java.j2`` is
written to ``src/main/java/pt/ulisboa/notas/Main.java``.

Rendering uses ``StrictUndefined``: a template that mentions a value Ankor did not
provide fails immediately, instead of silently writing an empty string into the
generated file.
"""

import shutil
from collections.abc import Mapping, Sequence
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

from jinja2 import Environment, StrictUndefined, TemplateError

from ankor.errors import AnkorError

TEMPLATE_SUFFIX = ".j2"


def make_environment() -> Environment:
    """Create the Jinja2 environment used for every template.

    * ``StrictUndefined``: unknown values are errors (see the module docstring);
    * ``keep_trailing_newline``: Jinja2 drops the final newline by default, which
      would leave generated files without one;
    * ``autoescape=False``: the output is source code and configuration, not HTML,
      so characters such as ``<`` must be written as they are.
    """
    return Environment(
        undefined=StrictUndefined,
        keep_trailing_newline=True,
        # Security note (ruff S701): escaping protects HTML pages from injected
        # markup; these files are not HTML and escaping would corrupt them.
        autoescape=False,  # noqa: S701
    )


def render_tree(
    template_dir: Path,
    destination: Path,
    context: Mapping[str, Any],
    copy_only: Sequence[str] = (),
) -> list[Path]:
    """Render or copy every file of ``template_dir`` into ``destination``.

    ``copy_only`` holds glob patterns (``*`` matches any characters) relative to
    ``template_dir``; matching files are copied as they are.

    Returns the created files, relative to ``destination``, in a stable order.
    ``destination`` is created if needed; existing files are never overwritten
    (the caller makes sure the project folder is new or empty).
    """
    if not template_dir.is_dir():
        raise AnkorError(f"The pack has no template folder: {template_dir}")

    environment = make_environment()
    created: list[Path] = []
    # `rglob("*")` walks the whole folder tree; sorting makes the order (and
    # therefore the output and the tests) the same on every machine.
    for source in sorted(template_dir.rglob("*")):
        if not source.is_file():
            continue  # folders are created on demand, from the file paths
        relative = source.relative_to(template_dir)
        # `fnmatch` compares a path with a glob pattern, e.g. ".ankor/prompts/*.j2".
        render = source.suffix == TEMPLATE_SUFFIX and not any(
            fnmatch(relative.as_posix(), pattern) for pattern in copy_only
        )
        target_relative = Path(render_text(environment, relative.as_posix(), context, relative))
        if render:
            target_relative = target_relative.with_suffix("")  # drop ".j2"

        target = destination / target_relative
        if target.exists():
            raise AnkorError(f"Refusing to overwrite an existing file: {target}")
        target.parent.mkdir(parents=True, exist_ok=True)

        if render:
            text = source.read_text(encoding="utf-8")
            target.write_text(render_text(environment, text, context, relative), encoding="utf-8")
        else:
            # `copy2` copies the content and the permission bits.
            shutil.copy2(source, target)
        created.append(target_relative)
    return created


def render_text(
    environment: Environment, text: str, context: Mapping[str, Any], origin: Path
) -> str:
    """Render one template string; ``origin`` names the template in error messages."""
    try:
        return environment.from_string(text).render(context)
    except TemplateError as error:
        # Raised for syntax errors and for undefined values (StrictUndefined).
        raise AnkorError(
            f"Could not render the template {origin}: {error}",
            hint="This is a problem in the pack; check the template and pack.yaml.",
        ) from error
