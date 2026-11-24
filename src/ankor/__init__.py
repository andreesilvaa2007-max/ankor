"""Ankor — a software engineering harness.

Creates software projects with engineering practices in place and lets AI coding
agents work within them.

This file makes ``src/ankor/`` a Python package and exposes the installed version
as ``ankor.__version__``.
"""

from importlib.metadata import PackageNotFoundError, version

# The version is not written anywhere in the code. When the package is built,
# hatch-vcs derives it from the latest Git tag (ADR-0049) and records it in the
# package metadata; `importlib.metadata.version` reads it back from there.
try:
    __version__ = version("ankor")
except PackageNotFoundError:
    # The source tree is being used without the package being installed
    # (for example, a file copied elsewhere), so no metadata exists.
    __version__ = "0.0.0"

# Names exported by `from ankor import *`.
__all__ = ["__version__"]
