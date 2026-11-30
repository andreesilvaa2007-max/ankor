"""Every third-party GitHub Action is pinned to a full commit SHA.

A tag such as ``@v10`` can be moved to other code by the action's owner, or may
not exist at all (``astral-sh/setup-uv@v10`` does not, which broke the CI of a
generated project). A 40-character commit SHA always means the same code;
Dependabot updates it. Actions published by GitHub itself (``actions/…``) may use
version tags.

The test covers Ankor's own workflows and the workflows of every pack template.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[2]
WORKFLOWS = sorted(
    [
        *ROOT.glob(".github/workflows/*.yml"),
        *ROOT.glob("src/ankor/packs/*/template/.github/workflows/*.yml"),
    ]
)
USES = re.compile(r"^\s*-?\s*uses:\s*(?P<action>[^@\s]+)@(?P<ref>\S+)")
FIRST_PARTY = ("actions/", "github/")


def third_party_references() -> list[tuple[str, str, str]]:
    """(workflow file, action, reference) for each third-party action used."""
    found = []
    for workflow in WORKFLOWS:
        for line in workflow.read_text(encoding="utf-8").splitlines():
            match = USES.match(line)
            if match and not match["action"].startswith(FIRST_PARTY):
                found.append((str(workflow.relative_to(ROOT)), match["action"], match["ref"]))
    return found


def test_workflows_were_found() -> None:
    assert len(WORKFLOWS) >= 4


@pytest.mark.parametrize(("workflow", "action", "ref"), third_party_references())
def test_third_party_actions_are_pinned_to_a_commit(workflow: str, action: str, ref: str) -> None:
    assert re.fullmatch(r"[0-9a-f]{40}", ref), f"{workflow}: {action}@{ref} is not a commit SHA"
