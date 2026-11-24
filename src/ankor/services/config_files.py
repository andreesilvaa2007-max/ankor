"""Read YAML configuration files safely and validate them against a model.

Two rules from the decisions apply to every configuration file Ankor reads:

* YAML is always parsed with ``yaml.safe_load``, which only builds plain data
  (text, numbers, lists, dictionaries). ``yaml.load`` could build arbitrary Python
  objects from tags such as ``!!python/object``, which is a known way to run code
  from a malicious file (ADR-0009);
* the data is validated with a Pydantic model, and any problem becomes an
  :class:`~ankor.errors.AnkorError` that names the file and the faulty field
  (ADR-0010), for example::

      Invalid configuration in packs/java/pack.yaml:
        steps.2.command: Field required
"""

from pathlib import Path

import yaml
from pydantic import BaseModel, ValidationError

from ankor.errors import AnkorError


def load_yaml_model[M: BaseModel](path: Path, model: type[M]) -> M:
    """Load the YAML file at ``path`` and validate it as ``model``.

    Raises :class:`AnkorError` when the file is missing, is not valid YAML, or does
    not match the model.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        raise AnkorError(f"Configuration file not found: {path}") from error

    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as error:
        # PyYAML's message already includes the line and column of the problem.
        raise AnkorError(f"{path} is not valid YAML:\n{error}") from error

    try:
        return model.model_validate(data)
    except ValidationError as error:
        raise AnkorError(
            f"Invalid configuration in {path}:\n{format_validation_error(error)}",
            hint="Fix the fields listed above; see the reference documentation for the format.",
        ) from error


def format_validation_error(error: ValidationError) -> str:
    """Turn Pydantic's error list into one readable line per problem.

    Each location is a path through the data, such as ``('steps', 2, 'command')``,
    shown as ``steps.2.command``. A problem with the file as a whole has an empty
    location and is shown as ``(file)``.
    """
    lines = []
    for problem in error.errors():
        location = ".".join(str(part) for part in problem["loc"]) or "(file)"
        lines.append(f"  {location}: {problem['msg']}")
    return "\n".join(lines)
