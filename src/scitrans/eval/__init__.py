"""Evaluation subpackage initialization.

This package defines metrics and utility functions for assessing
translation quality, layout fidelity and glossary adherence.  These
metrics allow you to quantify improvements as you iterate on the
pipeline.  The following modules are provided:

* :mod:`scitrans.eval.layout` – functions for computing intersection
  over union (IoU) of bounding boxes and composite layout fidelity
  scores.
* :mod:`scitrans.eval.terms` – helper for measuring glossary term
  coverage and preservation accuracy.
* :mod:`scitrans.eval.mt` – wrappers around external libraries
  (``sacrebleu``, ``unbabel‑comet``) to compute chrF++ and
  COMETKiwi scores when available.
"""

from . import layout, terms, mt  # noqa: F401

__all__ = ["layout", "terms", "mt"]