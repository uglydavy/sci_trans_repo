"""DOCX ingestion via conversion to PDF for SciTrans‑LM.

This module handles Microsoft Word documents (.docx and .doc) by
converting them to PDF and then delegating extraction to the PDF
ingest module.  On Windows and macOS we use `docx2pdf`, which wraps
native applications.  On Linux we attempt to invoke LibreOffice
(`soffice`) in headless mode.  If no converter is available, a
`RuntimeError` is raised.

The conversion is performed into a temporary directory located next to
the input file.  The resulting PDF is passed to
`ingest/pdf.extract_spans` for span extraction.  After conversion
completes you may wish to clean up the intermediate PDF manually.

See `METHOD.md` for rationale.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from typing import List, Optional

from . import pdf as pdf_ingest

try:
    from docx2pdf import convert as docx2pdf_convert  # type: ignore
except ImportError:
    docx2pdf_convert = None  # type: ignore


def _convert_docx_to_pdf(docx_path: Path, out_dir: Path) -> Path:
    """Convert a DOCX file to PDF using docx2pdf or LibreOffice.

    Args:
        docx_path: Path to the input DOCX file.
        out_dir: Directory where the temporary PDF should be stored.

    Returns:
        Path to the converted PDF file.

    Raises:
        RuntimeError: If no suitable converter is available on this platform.
    """
    out_pdf = out_dir / (docx_path.stem + ".pdf")
    if docx2pdf_convert is not None:
        # On Windows and macOS, docx2pdf wraps native conversion APIs.
        docx2pdf_convert(str(docx_path), str(out_pdf))
        return out_pdf

    # Fallback: attempt to call LibreOffice.  This requires soffice to be in PATH.
    soffice = shutil.which("soffice")  # type: ignore
    if soffice:
        result = subprocess.run(
            [
                soffice,
                "--headless",
                "--convert-to",
                "pdf",
                str(docx_path),
                "--outdir",
                str(out_dir),
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise RuntimeError(f"LibreOffice failed to convert DOCX: {result.stderr}")
        return out_pdf

    raise RuntimeError(
        "No DOCX→PDF converter available; install docx2pdf or LibreOffice."
    )


def extract_spans(docx_path: Path, pages: Optional[str] = None) -> List[dict]:
    """Extract text spans from a DOCX document by converting to PDF.

    Args:
        docx_path: Path to the input DOCX or DOC file.
        pages: Optional page selection to pass through to PDF ingestion.

    Returns:
        A list of span dictionaries as returned by
        :func:`scitrans.ingest.pdf.extract_spans`.

    Raises:
        RuntimeError: If conversion to PDF is not possible on this platform.
    """
    tmp_dir = Path(docx_path).with_suffix("").parent
    pdf_path = _convert_docx_to_pdf(docx_path, tmp_dir)
    # You may choose to delete the temporary PDF after extraction.  For
    # reproducibility and debugging, we leave it in place.
    return pdf_ingest.extract_spans(pdf_path, pages)