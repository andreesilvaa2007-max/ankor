"""Licence texts for generated projects (ADR-0028).

The texts live in ``src/ankor/licenses/`` (see the README there for their source).
They belong to Ankor rather than to a language pack because a licence does not
depend on the language. ``ankor new`` writes one to ``LICENSE`` only when a licence
other than ``none`` is chosen.
"""

from importlib import resources

# Licence identifiers accepted by `--license` (other than "none"), mapped to files.
LICENSE_FILES = {"mit": "mit.txt", "apache-2.0": "apache-2.0.txt", "gpl-3.0": "gpl-3.0.txt"}


def license_text(license_id: str, *, year: int, holder: str) -> str | None:
    """Return the text of ``license_id`` for the given year and copyright holder.

    Returns ``None`` for ``"none"``. Only the MIT text has placeholders; the
    Apache 2.0 and GPL 3.0 texts are published to be copied unchanged.
    """
    if license_id == "none":
        return None
    file_name = LICENSE_FILES[license_id]  # an unknown id is a bug: the model validated it
    # `resources.files` finds the folder inside the installed package (as for packs).
    text = (resources.files("ankor") / "licenses" / file_name).read_text(encoding="utf-8")
    return text.replace("[year]", str(year)).replace("[fullname]", holder)
