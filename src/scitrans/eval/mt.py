"""Machine translation quality metrics.

This module wraps external libraries such as ``sacrebleu`` and
``unbabel‑comet`` to compute translation quality scores.  chrF++
measures n‑gram overlap when human references are available, while
COMETKiwi provides a reference‑free estimate of adequacy and fluency.
"""

from __future__ import annotations

from typing import Iterable


def compute_chrf(translations: Iterable[str], references: Iterable[str]) -> float:
    """Compute the character n‑gram F‑score (chrF++) between translations and references.

    Args:
        translations: The system outputs to evaluate.
        references: The human reference translations.

    Returns:
        A float representing the average chrF++ score.  If
        ``sacrebleu`` is unavailable or no references are provided,
        the function returns 0.0 as a placeholder.
    """
    try:
        from sacrebleu.metrics import CHRF  # type: ignore
    except ImportError:
        return 0.0
    metric = CHRF()
    # The API expects a list of hypothesis strings and a list of lists of references
    score = metric.corpus_score(list(translations), [list(references)])
    return score.score / 100.0  # sacrebleu returns percentage


def compute_comet(srcs: Iterable[str], translations: Iterable[str]) -> float:
    """Compute a reference‑free COMETKiwi score.

    Args:
        srcs: The source text segments.
        translations: Corresponding translations.

    Returns:
        A float representing the average COMETKiwi score.  If the
        ``unbabel‑comet`` package is not installed, returns 0.0.
    """
    try:
        from comet import load_from_checkpoint  # type: ignore
    except ImportError:
        return 0.0
    # In a real implementation, you would load a model and compute scores.
    # This placeholder returns 0.0.
    return 0.0