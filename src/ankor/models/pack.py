"""The format of ``pack.yaml``: how a language pack describes itself (ADR-0008, ADR-0009).

A pack teaches Ankor one language. Its ``pack.yaml`` lists:

* the **steps** that ``ankor check`` runs (format, lint, build, tests…), each with
  the command to run inside the project container, the steps it depends on and
  whether it is fast enough for ``ankor check --fast`` (ADR-0044);
* the **run command** used by ``ankor run`` (ADR-0072);
* the **static analysis tools** it offers and the named **profiles** that group
  them (ADR-0039, ADR-0040);
* the default **coverage thresholds** (ADR-0035).

Example::

    name: java
    description: Java 21 command-line program built with Maven
    run: {build: ["./mvnw", "package"], command: ["java", "-jar", "target/app.jar"]}
    coverage: {lines: 80, branches: 70}
    analysis:
      tools: [spotless, nullaway, checkstyle]
      profiles: {basic: [spotless, nullaway], recommended: [spotless, nullaway, checkstyle]}
      default_profile: recommended
    steps:
      - {name: format, command: ["./mvnw", "spotless:check"], fast: true, tool: spotless}
      - {name: build, command: ["./mvnw", "compile"]}
      - {name: tests, command: ["./mvnw", "test"], needs: [build]}
"""

import re
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class StrictModel(BaseModel):
    """Base for every configuration model.

    ``extra="forbid"`` turns an unknown key (often a typo such as ``comand``) into a
    validation error instead of silently ignoring it; ``frozen=True`` makes loaded
    configuration read-only.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)


class Step(StrictModel):
    """One verification step run by ``ankor check``."""

    name: str = Field(min_length=1, description="Name shown in the check output.")
    command: list[str] = Field(min_length=1, description="Command run in the container.")
    needs: list[str] = Field(
        default_factory=list, description="Steps that must pass before this one runs."
    )
    fast: bool = Field(default=False, description="Included in `ankor check --fast`.")
    tool: str | None = Field(
        default=None, description="Analysis tool that must be enabled for this step to run."
    )
    fail_if_output_matches: str | None = Field(
        default=None,
        description="Regular expression; the step fails when its output matches it, even if the"
        " command exits with code 0. For tools that report errors without a failing exit code.",
    )

    @field_validator("fail_if_output_matches")
    @classmethod
    def check_pattern(cls, pattern: str | None) -> str | None:
        """The pattern must be a valid regular expression, so a typo fails at load time."""
        if pattern is not None:
            try:
                re.compile(pattern)
            except re.error as error:
                raise ValueError(f"not a valid regular expression: {error}") from error
        return pattern


class RunCommand(StrictModel):
    """How ``ankor run`` builds and starts the project's program (ADR-0072).

    ``build`` runs first (output captured, shown only if it fails); ``command`` then
    runs with the arguments typed after ``--`` appended, attached to the terminal.
    Both may use placeholders such as ``{project.name}``.
    """

    build: list[str] | None = Field(default=None, description="Command that builds the program.")
    command: list[str] = Field(min_length=1, description="Command that runs the program.")


class AgentFormat(StrictModel):
    """The command the task agent's hook runs after each edit (ADR-0058)."""

    command: list[str] = Field(min_length=1)
    tool: str | None = Field(default=None, description="Only when this tool is enabled.")


class CoverageThresholds(StrictModel):
    """Minimum test coverage, in percent (ADR-0035)."""

    lines: int = Field(default=80, ge=0, le=100)
    branches: int = Field(default=70, ge=0, le=100)


class AnalysisOptions(StrictModel):
    """Static analysis tools a pack offers and the profiles grouping them (ADR-0040)."""

    tools: list[str] = Field(min_length=1)
    profiles: dict[str, list[str]] = Field(min_length=1)
    default_profile: str

    @model_validator(mode="after")
    def check_profiles(self) -> Self:
        """Every profile may only use offered tools, and the default must exist."""
        offered = set(self.tools)
        for profile, tools in self.profiles.items():
            unknown = sorted(set(tools) - offered)
            if unknown:
                raise ValueError(f"profile '{profile}' uses unknown tools: {', '.join(unknown)}")
        if self.default_profile not in self.profiles:
            raise ValueError(f"default_profile '{self.default_profile}' is not a profile")
        return self


class Pack(StrictModel):
    """A complete, validated ``pack.yaml``."""

    name: str = Field(pattern=r"^[a-z][a-z0-9-]*$", description="Used with `--lang`.")
    description: str
    uses_package: bool = Field(
        default=False, description="Whether `ankor new` asks for a package name (Java)."
    )
    run: RunCommand | None = Field(default=None, description="How `ankor run` runs the program.")
    agent_format: AgentFormat | None = Field(
        default=None, description="Formatter run after each edit by the task agent."
    )
    prepare: list[list[str]] = Field(
        default_factory=list,
        description="Commands run on the host, in the new project, before its first commit"
        " (for example `uv lock`).",
    )
    copy_only: list[str] = Field(
        default_factory=list,
        description="Template paths (glob patterns) copied without rendering, even if they end"
        " in .j2: files that are themselves templates in the generated project.",
    )
    coverage: CoverageThresholds = Field(default_factory=CoverageThresholds)
    analysis: AnalysisOptions | None = None
    steps: list[Step] = Field(min_length=1)

    @model_validator(mode="after")
    def check_steps(self) -> Self:
        """Step names are unique, dependencies exist and contain no cycle."""
        names = [step.name for step in self.steps]
        duplicates = sorted({name for name in names if names.count(name) > 1})
        if duplicates:
            raise ValueError(f"duplicate step names: {', '.join(duplicates)}")

        for step in self.steps:
            missing = sorted(set(step.needs) - set(names))
            if missing:
                raise ValueError(f"step '{step.name}' needs unknown steps: {', '.join(missing)}")
            if step.tool is not None and (
                self.analysis is None or step.tool not in self.analysis.tools
            ):
                raise ValueError(f"step '{step.name}' uses unknown tool '{step.tool}'")

        # A cycle (a needs b, b needs a) would make `ankor check` wait forever.
        # Depth-first search: reaching a step that is still "in progress" means a cycle.
        needs = {step.name: step.needs for step in self.steps}
        state: dict[str, str] = {}  # name -> "visiting" | "done"

        def visit(name: str, path: list[str]) -> None:
            if state.get(name) == "done":
                return
            if state.get(name) == "visiting":
                raise ValueError(
                    f"steps depend on each other in a cycle: {' -> '.join([*path, name])}"
                )
            state[name] = "visiting"
            for dependency in needs[name]:
                visit(dependency, [*path, name])
            state[name] = "done"

        for name in names:
            visit(name, [])
        return self
