"""Ingest subpackage initialization.

This file ensures that submodules in the :mod:`scitrans.ingest` package
are imported when the package is first accessed.  Without these
imports, attributes such as :data:`scitrans.ingest.pdf` would not
exist, causing ``AttributeError`` when referenced by the CLI.  By
importing the concrete modules here, we expose them at the package
level and make it easy to access their functions via ``scitrans.ingest``.

The ingest package contains modules to extract text spans and
associated layout/style information from documents.  Currently, there
are two back‑ends:

* :mod:`scitrans.ingest.pdf` – extract spans from PDF files using
  PyMuPDF.
* :mod:`scitrans.ingest.docx` – convert DOCX files to PDF then reuse
  the PDF extractor.

More ingest back‑ends (e.g. for HTML or scanned images) could be added
here later by following the same pattern.
"""

# Import submodules so that attributes like ``scitrans.ingest.pdf`` are
# defined.  Without these imports, ``cli.py`` would fail at runtime
# when trying to access ``ingest.pdf.extract_spans``.
from . import pdf, docx  # noqa: F401

__all__ = ["pdf", "docx"]