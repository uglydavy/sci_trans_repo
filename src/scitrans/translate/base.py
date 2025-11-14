"""Abstract base class for translation back‑ends.

Translation back‑ends are responsible for converting source language
text into the target language.  The SciTrans‑LM pipeline delegates
the translation of each translatable span to a `Translator` instance.
This module defines the API that all concrete translator classes must
implement.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable, List


class Translator(ABC):
    """Abstract base class defining the translation interface.

    Subclasses must implement the :meth:`translate_all` method.  You may
    also override the constructor to accept configuration parameters (e.g.,
    API keys, model names) but you should call ``super().__init__()``.
    """

    @abstractmethod
    def translate_all(self, segments: Iterable[str]) -> List[str]:
        """Translate a sequence of text segments.

        Args:
            segments: An iterable of source language strings. Each string
                corresponds to the text of a single span or block.

        Returns:
            A list of translated strings, with the same length and order
            as the input. Each output element is the translation of the
            corresponding input element.
        """
        raise NotImplementedError