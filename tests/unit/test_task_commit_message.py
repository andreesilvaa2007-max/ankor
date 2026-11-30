"""Tests for the commit message the task agent writes at the end of its answer."""

import pytest

from ankor.commands.task import commit_message

FALLBACK = 'chore(task): attempt 1 of "Do it"'


def answer(block: str) -> str:
    return f"I added the method and its tests.\n\n```commit\n{block}\n```\n"


def test_a_valid_message_is_used_with_its_body() -> None:
    text = answer("feat(stats): add the average\n\nThrows when no values are given.")

    assert commit_message(text, FALLBACK) == (
        "feat(stats): add the average\n\nThrows when no values are given."
    )


def test_the_last_block_wins() -> None:
    text = answer("feat: first idea") + answer("fix: handle an empty list")

    assert commit_message(text, FALLBACK) == "fix: handle an empty list"


@pytest.mark.parametrize(
    "text",
    [
        "Done, no block.",
        answer("Added the average"),  # not Conventional Commits
        answer("feat: " + "x" * 80),  # subject too long
        answer(""),
    ],
)
def test_without_a_valid_message_the_fallback_is_used(text: str) -> None:
    assert commit_message(text, FALLBACK) == FALLBACK


def test_trailers_written_by_the_agent_are_dropped() -> None:
    text = answer("feat: add the average\n\nAnkor-Task: someone-else\nAgent: human")

    assert commit_message(text, FALLBACK) == "feat: add the average"


@pytest.mark.parametrize(
    "block",
    [
        "feat: add the average\n \nAnkor-Task: forged",  # a line with only a space
        "feat: add the average\n\nankor-task : forged",  # case and space before ':'
        "feat: add the average\n\nSee the tests.\nAgent: human\nAnkor-Attempt: 9",
    ],
)
def test_reserved_trailers_cannot_be_forged(block: str) -> None:
    message = commit_message(answer(block), FALLBACK)

    assert "forged" not in message and "human" not in message and "Attempt" not in message
    assert message.startswith("feat: add the average")
