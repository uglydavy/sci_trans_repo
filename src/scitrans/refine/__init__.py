"""Refinement subpackage for SciTrans‑LM.

This package contains tools to estimate the quality of initial
translations and retranslate low‑quality segments using a large
language model.  The default implementation is a no‑op; you can
augment it with COMETKiwi scoring and context‑aware retranslation as
described in `docs/METHOD.md`.
"""

from . import comet_filter, refine_llm  # noqa: F401  - imported for side effects

__all__ = ["comet_filter", "refine_llm"]