"""Glossary subpackage.

This package exposes the :mod:`enforce` module that loads YAML
glossaries and applies them to translated segments.  See
`scitrans/docs/METHOD.md` for details.
"""

from . import enforce  # noqa: F401  - imported for side effects

__all__ = ["enforce"]