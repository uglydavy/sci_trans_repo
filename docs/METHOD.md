# Methodology

This document serves as the “Methods” section for the **SciTrans‑LM**
project.  It explains the rationale behind each module, outlines
algorithms, and references the relevant literature.  As you implement
and evaluate new features, append diagrams, pseudocode, and links
here so the narrative stays aligned with your thesis.

## 1. Ingestion

### 1.1 PDF span extraction

We rely on **PyMuPDF** to open and parse PDF documents.  Each page
exposes a `get_text("rawdict")` method that yields a nested structure:

* **blocks** – contiguous regions of text or images;
* **lines** – rows of text within blocks;
* **spans** – runs of text sharing the same font and size.

The `ingest/pdf.py` module iterates over pages and collects spans
that contain non‑whitespace text.  For each span we record:

* `page`: zero‑based page index;
* `bbox`: a 4‑tuple `(x0, y0, x1, y1)` describing the bounding box in
  PDF coordinate space;
* `text`: the actual string;
* `font`: the font name (e.g., `TimesNewRomanPS-BoldMT`);
* `size`: font size in points;
* `flags`: an integer bitmask encoding italic and fixed‑pitch hints.

By using spans rather than larger blocks, we can later overlay
translated text and preserve **mixed styles** (bold/italic) and sizes
within a single line.  This level of detail is critical for
scientific documents where emphasis and symbols have semantic
meaning.

### 1.2 DOCX conversion

DOCX files are not parsed directly.  Instead, we convert them to
PDF using:

* **docx2pdf** on Windows/macOS – it leverages Microsoft Word or
  macOS Preview to accurately render complex layouts;
* **LibreOffice** (headless) on Linux – invoked via the `soffice` CLI.

After conversion, the resulting PDF is passed back into the PDF span
extractor.  This two‑step approach avoids the need to implement
separate logic for DOCX and ensures that layout information is
consistent across input formats.

### 1.3 Page selection

The CLI accepts a `--pages` argument, allowing you to translate only
selected pages.  The helper `_parse_pages` interprets comma‑separated
lists and ranges like `"1,3-5"`.  It converts them into zero‑based
page indices and filters the extracted spans accordingly.

## 2. Classification

Scientific documents mix plain text with formulas, code, tables and
figures.  Translating these verbatim can corrupt mathematical
expressions or variable names.  The `classify/rules.py` module
implements lightweight heuristics to label **protected** and
**translatable** spans:

* **Math patterns** – spans containing LaTeX delimiters (e.g., `$…$`,
  `\(…\)`), Greek letters, or a high proportion of non‑alphanumeric
  symbols are treated as formulas and protected.
* **Code patterns** – monospaced fonts (e.g., `Courier`), backtick
  delimited snippets, or a high ratio of punctuation/digits mark code.
* **Other heuristics** – spans with no alphabetical characters (e.g.,
  page numbers) are ignored.

These rules are deliberately conservative.  If you wish to reduce
false positives, you can incorporate **DocLayout‑YOLO** or other
layout models by implementing `classify/layout_yolo.py`.

Protected spans are passed unchanged to the renderer.  Translatable
spans are sent to the translation module in reading order.

## 3. Translation

The `translate` subpackage defines a simple interface:

```python
class Translator(ABC):
    def translate_all(self, segments: Iterable[str]) -> list[str]:
        """Translate a sequence of strings into the target language."""
        raise NotImplementedError
```

Two implementations are provided:

* **DummyTranslator** – returns the input strings unchanged.  This
  lets you verify ingestion and rendering without incurring API
  costs.
* **OpenAITranslator (stub)** – outlines where to integrate an LLM
  translation back‑end.  You will need to supply your API key and
  implement batching, context windows, and prompts that include
  glossary information and page context.

In your thesis, you may experiment with different back‑ends
(e.g. mT5, GPT‑4, or Marian MT) and analyse their strengths and
weaknesses.  Document your prompts and settings here.

## 4. Glossary Enforcement

Terminology control is a hallmark of high‑quality technical
translation.  SciTrans‑LM uses a YAML glossary file (`data/glossary`
directory) to specify:

* **Term mappings** – source phrases and their desired translations.
* **Preservation** – terms that must not be translated (DNTR), such as
  product names, algorithms or dataset IDs.

The `glossary/enforce.py` module loads this file, compiles regular
expressions and applies two post‑processing steps to the translated
segments:

1. Replace DNTR terms in the translation with the original source term.
2. Replace occurrences of glossary entries with the specified target
   phrase, respecting case sensitivity.

You may augment this with **pre‑prompting** (feeding the glossary to
the LLM) and **post‑audit** (scanning for missed terms and re‑asking
the model).  Add your findings and improvements here.

## 5. Refinement

Even strong LLMs can produce inconsistent or low‑quality segments.
The refinement stage aims to detect and fix these:

* **Quality estimation** – COMETKiwi【684689106706236†L64-L69】 provides a reference‑free score for each
  candidate translation.  The `refine/comet_filter.py` module will
  call COMET on each segment and identify those below a threshold.
* **Selective retranslation** – For flagged segments, `refine_llm.py`
  will re‑prompt the translation model with additional context (e.g.,
  preceding and following sentences, or a summary of the page) and
  enforce the glossary again.

This “Translate→Estimate→Refine” loop is inspired by the TEaR
framework for constrained translation.  As you implement it, record
performance trade‑offs (e.g., time vs. quality) and adjust the
thresholds accordingly.

## 6. Rendering

The goal of the rendering stage is to **overlay** translated text
onto the original PDF while preserving layout and style.  The
`render/overlay.py` module currently performs a direct copy of the
input PDF for convenience.  To complete this module you will:

1. Use PyMuPDF’s `insert_htmlbox` or `TextWriter` to insert
   translated spans at their original bounding boxes.  The HTML
   approach lets you mix bold (`<b>`), italic (`<i>`) and set sizes
   via inline styles.
2. Preserve protected spans by drawing the original text at the
   appropriate location.
3. Write the resulting PDF to the output path.

Because PDF coordinate systems and font metrics can be tricky,
progressively test this stage on simple documents and adjust the
placement until the translated and original documents align.

## 7. Evaluation

To assess your system quantitatively, implement the following
metrics in the `eval/` subpackage:

1. **Layout fidelity** – measure how closely the translated PDF
   aligns with the original geometry and style.  Compute the
   Intersection‑over‑Union (IoU) of bounding boxes and the percentage
   of spans where bold/italic flags and sizes match.  See
   `eval/layout.py` for the formulas.
2. **Glossary adherence** – calculate the proportion of glossary
   entries correctly realized and DNTR terms preserved.  `eval/terms.py`
   contains the scaffolding for this.
3. **Translation quality** – use COMETKiwi to estimate adequacy and
   sacrebleu’s chrF++ to compute similarity when references are
   available.  The `eval/mt.py` module wraps these tools.

As you run experiments, fill in the evaluation section of your thesis
with tables and graphs summarizing these metrics.  Compare your
system against simple baselines such as plain chunk‑based LLM
translation and existing tools like PDFMathTranslate.

## 8. Training and Fine‑Tuning

SciTrans‑LM is designed to interface with **pre‑trained** translation
models.  It does not train models from scratch.  However, you may
wish to fine‑tune or adapt an LLM on domain‑specific data.  The
general workflow would be:

1. Collect parallel or comparable corpora in the target domain (e.g.,
   scientific abstracts in English and French).
2. Preprocess the data (clean, align, normalize) and split into
   training/validation/test sets.
3. Fine‑tune a base model (e.g. mT5, MarianMT) using the library of
   your choice (e.g. Hugging Face’s Transformers).  Record hyper‑
   parameters and training curves.
4. Replace the `DummyTranslator` with your fine‑tuned model and
   evaluate using the pipeline.

Document every step—datasets, model checkpoints, training commands—so
that reviewers can reproduce your work.  Note that training large
models may not be feasible within this thesis timeframe; consider
starting with smaller models or few‑shot adaptation.

## 9. Future Extensions

There are numerous avenues for extending SciTrans‑LM beyond the
initial thesis:

* Support additional languages (e.g., German, Chinese) by adding
  glossaries and adapting translation back‑ends.
* Integrate OCR (e.g., with OCRmyPDF) to handle scanned PDFs.
* Improve classification with neural layout models like
  DocLayout‑YOLO to reduce false positives.
* Implement user feedback loops, where corrections from scientists
  are ingested to update the glossary or retrain the model.
* Provide a web UI using Gradio or Streamlit for interactive
  translation and preview.

Feel free to add your own ideas here and explore them after your
thesis.

---

## 10. Results and Discussion Placeholder

When writing your thesis, reserve a chapter for **Results and
Discussion**.  At the moment, SciTrans‑LM is a template with
placeholder implementations.  As you implement the modules and run
experiments, populate this section with:

* Quantitative tables summarizing layout fidelity, glossary adherence
  and translation quality for each configuration (see
  `docs/EVAL.md` for a suggested table format).
* Qualitative examples (e.g. screenshots) showing how the overlay
  preserves formatting or fails under certain conditions.
* A narrative explaining why certain design choices improved or
  degraded performance.

By drafting this section early, you create a clear roadmap of what
results you need to produce and how they will feed into your thesis
narrative.