"""Tests for the ``commit-msg`` hook script in ``scripts/``.

The script is not part of the ``ankor`` package, so it is loaded from its file with
:mod:`importlib.util` instead of a normal import.
"""

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

SCRIPT = Path(__file__).parents[2] / "scripts" / "check_commit_message.py"


def load_script() -> ModuleType:
    """Import ``scripts/check_commit_message.py`` as a module."""
    spec = importlib.util.spec_from_file_location("check_commit_message", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # runs the file, defining its functions
    return module


script = load_script()


# `parametrize` runs the same test once for each value in the list.
@pytest.mark.parametrize(
    "message",
    [
        "feat: add ankor new",
        "fix(check): report the failing step\n\nLonger explanation.",
        "feat(cli)!: rename --json to --output-json",
        "docs(adr): add ADR-0079",
        "# Please enter the commit message\nchore: update uv.lock",
        "Merge pull request #6 from andreesilvaa2007-max/feat/cli",
        "Merge branch 'main' into feat/new",
        'Revert "feat: add ankor new"',
        "fixup! feat: add ankor new",
    ],
)
def test_valid_messages_are_accepted(message: str) -> None:
    assert script.is_valid(message)


@pytest.mark.parametrize(
    "message",
    [
        "added ankor new",
        "Feat: add ankor new",  # the type must be lower case
        "feature: add ankor new",  # unknown type
        "feat:add ankor new",  # missing space after the colon
        "feat: ",  # empty summary
        "",
        "# only comments\n",
    ],
)
def test_invalid_messages_are_rejected(message: str) -> None:
    assert not script.is_valid(message)


def test_main_reads_the_message_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    good = tmp_path / "GOOD_MSG"
    good.write_text("feat: add ankor new\n", encoding="utf-8")
    bad = tmp_path / "BAD_MSG"
    bad.write_text("wip\n", encoding="utf-8")

    assert script.main(["check_commit_message.py", str(good)]) == 0
    assert script.main(["check_commit_message.py", str(bad)]) == 1
    assert 'Commit message "wip"' in capsys.readouterr().err
