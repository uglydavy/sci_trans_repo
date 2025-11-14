"""Glossary adherence metrics.

This module provides functions to quantify how well a set of
translations adheres to glossary constraints.  Two key metrics are
reported:

* **Term Coverage** – fraction of glossary entries that appear in the
  translated text with the correct target term.
* **Preservation Accuracy** – fraction of do‑not‑translate terms that
  remain unchanged in the translations.

These measures help evaluate the effectiveness of glossary
enforcement during the translation stage.
"""

from __future__ import annotations

from typing import Iterable


def compute_glossary_adherence(
    translations: Iterable[str], glossary
) -> float:
    """Compute an aggregate glossary adherence score.

    Args:
        translations: The translated segments.
        glossary: An instance of :class:`scitrans.glossary.enforce.Glossary`.

    Returns:
        A float score between 0 and 1 representing adherence.  A more
        detailed breakdown can be provided if desired.

    Note:
        This is currently a placeholder.  In a complete version you
        would iterate over glossary entries, count occurrences in
        ``translations``, and compute coverage and preservation accuracy.
    """
    # TODO: implement real glossary adherence calculation
    return 0.0