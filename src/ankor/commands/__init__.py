"""Command implementations, one module per command (ADR-0008).

Each module here contains what a command actually does (for example,
``commands/run.py`` runs the project's program). Commands never talk to external
tools directly; they use :mod:`ankor.services`, so they can be tested with
mocked services. They also know nothing about the terminal: :mod:`ankor.cli`
parses what the user typed and calls these functions with ready-made values.
"""
