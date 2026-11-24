"""Validated configuration models (ADR-0010).

Each model describes the exact shape of a configuration file with Pydantic: which
fields exist, their types and their limits. Loading a file through a model either
returns a fully checked Python object or fails with a message naming the faulty
field, so the rest of Ankor never has to check configuration by hand.
"""
