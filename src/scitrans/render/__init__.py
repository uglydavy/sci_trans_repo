"""Rendering subpackage initialization.

The :mod:`scitrans.render` package provides functionality to
reconstruct translated documents by overlaying translated text onto
the original pages.  This step is responsible for preserving
layout, fonts and styles when writing the final PDF.

At present, the subpackage exposes a single module:

* :mod:`scitrans.render.overlay` – stubs for copying the input PDF
  and instructions on how to implement HTML‑based overlays using
  PyMuPDF.  You should replace the stubs with real rendering logic as
  you develop your thesis.
"""

from . import overlay  # noqa: F401

__all__ = ["overlay"]