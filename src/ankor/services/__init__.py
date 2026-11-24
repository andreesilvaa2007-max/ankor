"""Integrations with external tools and the outside world (ADR-0008).

Services are the only code in Ankor that runs other programs, reads or writes
files on behalf of a command, or prints to the terminal. Commands call services, so
tests can replace a service with a fake and check the command's logic without
Docker, Git or a real terminal.
"""
