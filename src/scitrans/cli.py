"""Command‑line interface for SciTrans‑LM.

This module defines a `main` function that parses command‑line
arguments and orchestrates the end‑to‑end translation pipeline.  You
can run it directly via `python -m scitrans.cli` or use the
console script created by `pip install -e .`.

Example usage::

    python -m scitrans.cli --input examples/sample.pdf --output output.pdf \
        --glossary data/glossary/en_fr.yml --pages 1-5

Currently, the pipeline implementation is minimal.  As you implement
each subpackage you should update the calls in `run_pipeline`.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from . import ingest, classify, translate, glossary, refine, render


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    """Parse command‑line arguments.

    Args:
        argv: Optional list of arguments to parse. Defaults to `None`,
            in which case `sys.argv[1:]` is used.

    Returns:
        A namespace populated with parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="Translate a scientific document while preserving layout and terminology."
    )
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to the input PDF or DOCX file to translate.",
    )
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Path where the translated PDF will be written.",
    )
    parser.add_argument(
        "--glossary",
        default=Path("data/glossary/en_fr.yml"),
        type=Path,
        help="Path to a YAML glossary file defining term translations and preservation.",
    )
    parser.add_argument(
        "--pages",
        default=None,
        type=str,
        help=(
            "Optional page selection. Use a comma‑separated list of 1‑based page numbers or ranges, e.g., "
            "'1,3-5' to process pages 1, 3, 4, and 5 only. If omitted, all pages are processed."
        ),
    )
    return parser.parse_args(argv)


def run_pipeline(
    input_path: Path, output_path: Path, glossary_path: Path, pages: Optional[str] = None
) -> None:
    """Run the translation pipeline from ingestion to rendering.

    This function stitches together the various submodules.  It first
    ingests the document, classifies protected regions, translates the
    remaining text, enforces glossary constraints, refines low‑quality
    segments, and finally renders the translated document to a new PDF.

    Args:
        input_path: Path to the source PDF or DOCX document.
        output_path: Destination path for the translated PDF.
        glossary_path: Path to a YAML glossary file.
        pages: Optional page selection string, e.g., '1-3,5'.

    Note:
        The implementation below is illustrative.  Replace the
        placeholders with actual calls to your modules as they are
        implemented.
    """
    # 1. Ingest: parse the input document into a sequence of spans.
    if input_path.suffix.lower() == ".pdf":
        spans = ingest.pdf.extract_spans(input_path, pages)
    elif input_path.suffix.lower() in {".docx", ".doc"}:
        spans = ingest.docx.extract_spans(input_path, pages)
    else:
        raise ValueError(f"Unsupported file type: {input_path.suffix}")

    # 2. Classify: mark spans that should be protected (equations, code, etc.).
    protected, translatable = classify.rules.protect_spans(spans)

    # 3. Translate: pass the translatable spans to your translation backend.
    translator = translate.dummy.DummyTranslator()  # Replace with a real translator
    raw_translation = translator.translate_all([s["text"] for s in translatable])

    # 4. Glossary: enforce glossary and do‑not‑translate constraints.
    glossary_model = glossary.enforce.Glossary(glossary_path)
    translated_segments = glossary_model.apply_glossary(raw_translation)

    # 5. Refinement: selectively re‑translate low‑quality segments.
    refined_segments = refine.comet_filter.refine_if_needed(translatable, translated_segments)

    # 6. Rendering: overlay the translated text back onto the document.
    render.overlay.write_pdf(
        input_path=input_path,
        output_path=output_path,
        protected_spans=protected,
        translated_spans=refined_segments,
    )

    print(f"Translation complete. Output saved to {output_path}")


def main(argv: Optional[list[str]] = None) -> None:
    """Entry point for the CLI.

    Parses arguments and invokes the pipeline.  This function exists
    so that `python -m scitrans.cli` works properly.
    """
    args = parse_args(argv)
    run_pipeline(
        input_path=args.input,
        output_path=args.output,
        glossary_path=args.glossary,
        pages=args.pages,
    )


if __name__ == "__main__":
    main()