"""Allow running Ankor with ``python -m ankor``.

When Python is started with ``-m ankor``, it runs this file. It does the same as the
``ankor`` command created from ``[project.scripts]`` in ``pyproject.toml``.
"""

from ankor.cli import main

# `__name__` is "__main__" only when this file is executed directly (as with
# `python -m ankor`), not when it is imported by another module.
if __name__ == "__main__":
    main()
