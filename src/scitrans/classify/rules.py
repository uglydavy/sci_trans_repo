"""Heuristic classification rules for protecting spans.

This module defines a simple function to separate spans into two
groups:

1. **Protected spans** – those that should **not** be translated.  These
   include formulas, code and special terms.  They will be
   reinserted verbatim after translation.
2. **Translatable spans** – ordinary prose to be sent to the
   translation back‑end.

The heuristics are intentionally conservative; if in doubt, a span is
treated as protected.  Later, a more sophisticated classifier or a
deep layout model can be plugged in via :mod:`layout_yolo`.
"""

from __future__ import annotations

import re
from typing import Iterable, List, Tuple

# Regular expressions to detect inline formulas or code.  These patterns
# capture common TeX delimiters and code fences.  They can be refined or
# expanded as needed.
_MATH_PATTERNS = [
    re.compile(r"\$[^$]+\$"),  # inline math `$...$`
    re.compile(r"\\\[[^\]]+\\\]"),  # display math `\[...\]`
    re.compile(r"\\\([^\)]+\\\)"),  # inline math `\(...\)`
]
_CODE_PATTERNS = [
    re.compile(r"`[^`]+`"),  # inline code in Markdown `` `...` ``
    re.compile(r"\b([a-zA-Z_][a-zA-Z0-9_]*)(\s*\()"),  # function call like foo(
]


def protect_spans(spans: Iterable[dict]) -> Tuple[List[dict], List[dict]]:
    """Separate spans into protected and translatable subsets.

    The function inspects each span’s text and font to decide whether
    it should be protected.  Heuristics include:

    * Presence of TeX delimiters (`$...$`, `\[...\]`, etc.).
    * Presence of inline code markers (backticks, function calls).
    * Use of monospaced fonts (often code) as indicated by the font name.

    Args:
        spans: An iterable of span dictionaries produced by
            :func:`scitrans.ingest.pdf.extract_spans`.

    Returns:
        A tuple `(protected, translatable)` where each element is a list of
        span dictionaries.  The protected spans are kept intact during
        translation and reinserted at their original locations.
    """
    protected: List[dict] = []
    translatable: List[dict] = []

    for span in spans:
        text = span["text"]
        font = span["font"].lower()
        should_protect = False
        # Check for math patterns
        for pattern in _MATH_PATTERNS:
            if pattern.search(text):
                should_protect = True
                break
        # Check for code patterns
        if not should_protect:
            for pattern in _CODE_PATTERNS:
                if pattern.search(text):
                    should_protect = True
                    break
        # Check for monospace fonts (common for code)
        if not should_protect:
            if any(monofont in font for monofont in ["courier", "consola", "monospace"]):
                should_protect = True
        # Additional heuristics can be added here
        if should_protect:
            protected.append(span)
        else:
            translatable.append(span)
    return protected, translatable