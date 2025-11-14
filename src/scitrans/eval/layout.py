"""Layout fidelity metrics for SciTrans‑LM.

This module defines functions to quantify how well the layout of the
translated PDF matches that of the source.  Key factors include the
intersection‑over‑union (IoU) of bounding boxes and the preservation
of font styles (bold, italic) and sizes.  A higher score indicates
better layout fidelity.
"""

from __future__ import annotations

from typing import Iterable, Tuple


def compute_iou(box_a: Tuple[float, float, float, float], box_b: Tuple[float, float, float, float]) -> float:
    """Compute the intersection over union (IoU) of two bounding boxes.

    Each box is given as a tuple ``(x0, y0, x1, y1)`` in PDF user
    coordinates.  The IoU is the area of overlap divided by the area
    of union and ranges from 0 (no overlap) to 1 (perfect overlap).

    Args:
        box_a: Bounding box of a source span.
        box_b: Bounding box of the corresponding translated span.

    Returns:
        A float between 0 and 1.
    """
    x0 = max(box_a[0], box_b[0])
    y0 = max(box_a[1], box_b[1])
    x1 = min(box_a[2], box_b[2])
    y1 = min(box_a[3], box_b[3])
    if x1 <= x0 or y1 <= y0:
        return 0.0
    inter_area = (x1 - x0) * (y1 - y0)
    area_a = (box_a[2] - box_a[0]) * (box_a[3] - box_a[1])
    area_b = (box_b[2] - box_b[0]) * (box_b[3] - box_b[1])
    union_area = area_a + area_b - inter_area
    return inter_area / union_area


def score_layout_fidelity(
    source_spans: Iterable[dict], translated_spans: Iterable[dict]
) -> float:
    """Compute a simple layout fidelity score.

    For each pair of source and translated spans (assumed to be aligned
    by order), we compute the IoU of their bounding boxes and the ratio
    of identical style attributes (bold/italic flags).  The final score
    is the average of these values across all spans.

    Args:
        source_spans: Spans extracted from the source document.
        translated_spans: Spans extracted from the translated document.

    Returns:
        A float score between 0 and 1, where 1 means perfect layout
        retention.

    Note:
        In a real implementation, you would extract translated spans
        after rendering the PDF and align them to source spans by
        location or content.  Here we return a placeholder value.
    """
    # TODO: implement real layout fidelity scoring once overlay is ready.
    return 0.0