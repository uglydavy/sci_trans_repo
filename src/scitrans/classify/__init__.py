"""Classification subpackage initialization.

The :mod:`scitrans.classify` package provides utilities to identify
portions of a document that should be protected from translation.
Currently it contains two modules:

* :mod:`scitrans.classify.rules` – heuristics for detecting inline
  math, code and other patterns that should not be translated.
* :mod:`scitrans.classify.layout_yolo` – a stub for integrating
  document‑layout models such as DocLayout‑YOLO.

Importing this package exposes these modules as attributes (e.g.,
``scitrans.classify.rules``) and registers them in ``__all__`` for
convenient wildcard imports.
"""

from . import rules, layout_yolo  # noqa: F401

__all__ = ["rules", "layout_yolo"]