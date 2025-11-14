"""PDF ingestion using PyMuPDF for SciTrans‑LM.

This module defines functions to extract *text spans* from PDF files.
A span is a contiguous run of characters sharing the same font, size
and style flags.  We record the bounding box and page index for each
span so that downstream modules can preserve layout and style when
overlaying translations.  See `METHOD.md` for a discussion of why
spans (rather than lines or blocks) are necessary.

Example output entry::

    {
        "page": 0,  # zero‑based page number
        "bbox": (x0, y0, x1, y1),  # bounding box in points
        "text": "An example span",
        "font": "Times-Roman",  # font name
        "size": 12.0,  # font size in points
        "flags": 0,  # bit flags; see PyMuPDF docs for interpretation
    }

"""

from __future__ import annotations

from pathlib import Path
from typing import Iterator, List, Optional, Set, Tuple

import fitz  # PyMuPDF


def _parse_pages(pages: Optional[str], page_count: int) -> Set[int]:
    """Parse a page selection string into a set of zero‑based indices.

    The `pages` string may be a comma‑separated list of numbers and
    ranges (e.g., `'1,3-5,7'`).  Input numbers are 1‑based; we convert
    them to zero‑based indices internally.  If `pages` is None, all
    pages are selected.

    Args:
        pages: A string specifying pages or ranges, or `None` to select
            all pages.
        page_count: Total number of pages in the document.

    Returns:
        A set of zero‑based page indices.
    """
    if pages is None:
        return set(range(page_count))

    selection: Set[int] = set()
    for part in pages.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_str, end_str = part.split("-", 1)
            start = int(start_str)
            end = int(end_str)
            for num in range(start, end + 1):
                selection.add(num - 1)
        else:
            selection.add(int(part) - 1)
    # Clip out‑of‑range indices
    return {i for i in selection if 0 <= i < page_count}


def extract_spans(pdf_path: Path, pages: Optional[str] = None) -> List[dict]:
    """Extract text spans from a PDF document.

    Args:
        pdf_path: Path to the input PDF file.
        pages: Optional page selection string (e.g., `'1-3,5'`).  If
            provided, only the specified pages are processed.

    Returns:
        A list of span dictionaries, each containing information about a
        contiguous run of text.  See module docstring for field details.
    """
    doc = fitz.open(pdf_path)
    selected_pages = _parse_pages(pages, doc.page_count)
    spans: List[dict] = []

    for i, page in enumerate(doc):
        if i not in selected_pages:
            continue
        # The 'rawdict' output returns a hierarchical structure:
        # blocks → lines → spans.  Blocks correspond to paragraphs or other
        # logical groupings; lines are single rows of text; spans group
        # characters with the same font and size.
        text_dict = page.get_text("rawdict")
        for block in text_dict.get("blocks", []):
            if block.get("type", 0) != 0:
                # Non‑text block (e.g., image).  Skip.
                continue
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    txt = span.get("text", "").strip()
                    if not txt:
                        # Skip empty spans (e.g., whitespace)
                        continue
                    spans.append(
                        {
                            "page": i,
                            "bbox": tuple(span["bbox"]),
                            "text": txt,
                            "font": span.get("font", ""),
                            "size": span.get("size", 0.0),
                            "flags": span.get("flags", 0),
                        }
                    )

    doc.close()
    return spans