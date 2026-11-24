"""Ask the user for missing values in the terminal (ADR-0014, ADR-0015).

Commands never call ``input`` or ``click.prompt`` directly; they go through these
functions. That keeps all terminal interaction in the services layer and lets
tests replace these functions with fakes that return fixed answers.

Each question shows its default in brackets, so pressing Enter accepts it.
"""

from collections.abc import Sequence

import click


def ask_text(question: str, default: str) -> str:
    """Ask for free text; Enter returns ``default``."""
    answer: str = click.prompt(question, default=default, show_default=True)
    return answer.strip()


def ask_choice(question: str, choices: Sequence[str], default: str) -> str:
    """Ask the user to pick one of ``choices``; any other answer is asked again."""
    # `click.Choice` lists the options after the question and re-asks on a typo.
    answer: str = click.prompt(
        question, type=click.Choice(list(choices)), default=default, show_default=True
    )
    return answer


def ask_percentage(question: str, default: int) -> int:
    """Ask for a whole number between 0 and 100."""
    answer: int = click.prompt(
        question, type=click.IntRange(0, 100), default=default, show_default=True
    )
    return answer
