"""Overlay translated text onto the original PDF.

This module contains functions to render translated spans back into a
PDF file while maintaining the original layout.  The recommended
approach uses PyMuPDF’s :meth:`fitz.Page.insert_htmlbox` or
:class:`fitz.TextWriter` to insert multi‑style text into precise
bounding boxes.  For now, the implementation simply copies the input
PDF to the output path.

As you develop this module, you should replace the stub with real
rendering logic.  See :mod:`docs.METHOD.md` for guidance on how to
preserve font size, bold/italic flags and bounding boxes when
overlaying text.  In particular, you will need to iterate over
``translatable_spans`` and ``protected_spans``, align them with their
original positions and insert the translated text using the proper
font names and sizes.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Iterable


def write_pdf(
    input_path: Path,
    output_path: Path,
    protected_spans: Iterable[dict],
    translated_spans: Iterable[str],
) -> None:
    """Write the translated PDF to disk.

    This function is responsible for reconstructing the final PDF.
    In a full implementation, you would use PyMuPDF to open the
    original PDF, iterate through pages, and insert translated text
    overlays.  Protected spans (equations, code) would be reinserted
    unchanged.

    Args:
        input_path: Original PDF file.
        output_path: Path to write the new PDF.
        protected_spans: A collection of span dictionaries that were
            not translated.
        translated_spans: The translated strings corresponding to the
            translatable spans.  The lengths of ``protected_spans``
            and ``translated_spans`` need not be equal; protected
            spans are reinserted based on their original positions.

    Note:
        This stub implementation simply copies the original PDF to the
        output path.  In the final implementation, you will iterate
        over pages, replace text spans with translations, and insert
        the protected spans unchanged.
    """
    # TODO: implement proper overlay logic using fitz (PyMuPDF).
    shutil.copyfile(input_path, output_path)