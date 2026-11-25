"""Tests for the licence texts."""

import pytest

from ankor.services.licenses import LICENSE_FILES, license_text


def test_mit_placeholders_are_filled() -> None:
    text = license_text("mit", year=2026, holder="André Gonçalves")

    assert text is not None
    assert text.startswith("MIT License")
    assert "Copyright (c) 2026 André Gonçalves" in text
    assert "[year]" not in text and "[fullname]" not in text


@pytest.mark.parametrize(
    ("license_id", "title"),
    [("apache-2.0", "Apache License"), ("gpl-3.0", "GNU GENERAL PUBLIC LICENSE")],
)
def test_other_licences_are_used_unchanged(license_id: str, title: str) -> None:
    text = license_text(license_id, year=2026, holder="ignored")

    assert text is not None
    assert title in text.splitlines()[0]
    assert "ignored" not in text


def test_no_licence_means_no_text() -> None:
    assert license_text("none", year=2026, holder="x") is None


def test_every_licence_choice_has_a_text() -> None:
    # Keeps LICENSE_FILES in step with the `License` values of the model.
    from typing import get_args

    from ankor.models.project_config import License

    assert set(LICENSE_FILES) == set(get_args(License)) - {"none"}
