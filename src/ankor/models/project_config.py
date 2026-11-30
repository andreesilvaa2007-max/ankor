"""The format of ``.ankor.yaml``: the configuration of a generated project.

``ankor new`` writes this file with the choices made when the project was created
(ADR-0014), and the other commands read it. The fields are documented in
``docs/reference/ankor-yaml.md``.
"""

from datetime import datetime
from typing import Literal

from pydantic import Field

from ankor.models.pack import CoverageThresholds, StrictModel

# The licences `ankor new --license` can write (ADR-0028).
License = Literal["mit", "apache-2.0", "gpl-3.0", "none"]


class ProjectInfo(StrictModel):
    """Name and (for Java) package of the project."""

    name: str = Field(pattern=r"^[A-Za-z][A-Za-z0-9_-]*$")
    package: str | None = Field(default=None, pattern=r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$")


class AnalysisChoice(StrictModel):
    """The static analysis selected for this project (ADR-0040)."""

    profile: str  # a profile of the pack, or "custom" when tools were picked one by one
    tools: list[str]


class AgentLimits(StrictModel):
    """Time and cost limits for `ankor task` (ADR-0068)."""

    attempt_timeout_minutes: int = Field(default=10, ge=1)
    max_turns: int = Field(default=30, ge=1)
    task_timeout_minutes: int = Field(default=30, ge=1)
    max_cost_usd: float | None = Field(default=None, gt=0)


class AgentSettings(StrictModel):
    """Which agent `ankor task` uses and how hard it may try (ADR-0053, ADR-0055)."""

    # Only a plain name: it selects the file agents/<name>.yaml (no paths).
    name: str = Field(default="claude", pattern=r"^[a-z][a-z0-9-]*$")
    max_attempts: int = Field(default=3, ge=1)
    limits: AgentLimits = Field(default_factory=AgentLimits)


class GitHubSettings(StrictModel):
    """Whether the project has a GitHub repository (ADR-0016)."""

    enabled: bool = False
    repo: str | None = Field(default=None, pattern=r"^[\w.-]+/[\w.-]+$")


class ProjectConfig(StrictModel):
    """A complete, validated ``.ankor.yaml``."""

    ankor_version: str  # version of Ankor that generated the project (ADR-0025)
    created_at: datetime
    project: ProjectInfo
    pack: str
    license: License = "none"
    analysis: AnalysisChoice | None = None
    coverage: CoverageThresholds = Field(default_factory=CoverageThresholds)
    agent: AgentSettings = Field(default_factory=AgentSettings)
    github: GitHubSettings = Field(default_factory=GitHubSettings)
