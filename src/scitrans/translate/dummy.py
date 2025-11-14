"""A dummy translator for testing.

This module provides a simple implementation of the
:class:`~scitrans.translate.base.Translator` interface that returns the
input text unchanged or with a trivial transformation.  It is
useful for testing the pipeline without making external API calls.
"""

from __future__ import annotations

from typing import Iterable, List

from .base import Translator


class DummyTranslator(Translator):
    """A translator that returns input text unchanged.

    You can configure this class to add a prefix or suffix to indicate
    that the text has passed through the translator.  This helps
    verify that the pipeline correctly replaces text segments.

    Args:
        prefix: A string to prepend to each translated segment.
        suffix: A string to append to each translated segment.
    """

    def __init__(self, prefix: str = "", suffix: str = "") -> None:
        super().__init__()
        self.prefix = prefix
        self.suffix = suffix

    def translate_all(self, segments: Iterable[str]) -> List[str]:
        """Return each segment unchanged, with optional prefix/suffix.

        Args:
            segments: An iterable of strings to return.

        Returns:
            A list of strings where each element is
            ``prefix + segment + suffix``.
        """
        return [f"{self.prefix}{seg}{self.suffix}" for seg in segments]