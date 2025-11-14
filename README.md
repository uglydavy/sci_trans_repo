# SciTrans-LM: Scientific Document Translation with Large Language Models

Welcome to **SciTrans‑LM**, a modular research prototype designed to
translate complex scientific documents (PDF or DOCX) while *preserving
layout, style,* and *terminology*.  This project builds on ideas from
open‑source tools like PDFMathTranslate but simplifies the pipeline and
focuses on English–French translation as a case study.  You can use
SciTrans‑LM as a baseline for your thesis, extend it with your own
translation back‑ends or layout models, and measure improvements with
repeatable metrics.

## Motivation

Technical papers, theses and manuals are often full of equations,
tables and code snippets.  Off‑the‑shelf machine translation systems
may translate these elements incorrectly (e.g. converting math
variables into words) or strip formatting such as **bold**, *italic*
and font sizes.  LLM‑based systems have recently made tremendous
strides in fluency but still struggle with document‑level coherence
and terminology consistency.  SciTrans‑LM provides a clear, modular
pipeline to investigate these challenges:

1. **Ingest:** Open PDF/DOCX files and extract text spans along
   with their bounding boxes, fonts and styles.
2. **Classify:** Identify and protect spans representing equations,
   code or other content that should not be sent to a translator.
3. **Translate:** Pass the remaining spans to a pluggable LLM
   back‑end.  A dummy translator is provided for testing.
4. **Glossary:** Enforce domain‑specific terminology or do‑not‑translate
   (DNTR) lists from YAML glossaries.
5. **Refine:** Optionally re‑translate low‑quality segments based on
   automatic metrics such as COMETKiwi or custom heuristics.
6. **Render:** Overlay the translated text onto the original PDF,
   preserving fonts, sizes and bold/italic flags.

By breaking the problem into stages, you can replace or improve one
component at a time and observe its impact on quality and layout
fidelity.

## Getting Started

To set up the project locally:

1. Install **Python 3.9** or later.  Note that some dependencies
   require Python 3.9 or higher【684689106706236†L64-L69】.
2. Create a virtual environment and install the dependencies from
   `requirements.txt`:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python3 -m pip install --upgrade pip
   python3 -m pip install -r requirements.txt
   ```

3. Install the package in editable mode so you can run the CLI
   directly and see code changes without reinstallation:

   ```bash
   python3 -m pip install -e .
   ```

4. Add a small test file in `examples/` named `sample.pdf` or use
   your own document.  Currently the repository does not include
   example PDFs to keep the history small.

5. Run the CLI on the sample document:

   ```bash
   python3 -m scitrans.cli --input examples/sample.pdf --output output.pdf
   ```

   If you want to restrict the translation to specific pages, use
   `--pages` with a comma‑separated list or ranges (e.g., `1,3-5`).

The CLI will extract spans, classify protected regions, invoke the
dummy translator, enforce the glossary, perform no refinement (by
default) and copy the input PDF to the output.  As you implement
translation and rendering, the output will evolve accordingly.

## Project Structure

At the top level you will find a single `src/scitrans` package where
all functionalities live.  The high‑level subpackages are:

| Subpackage      | Purpose                                                                    |
|-----------------|----------------------------------------------------------------------------|
| `ingest/`       | open PDF/DOCX files, extract text spans and style information               |
| `classify/`     | heuristics to detect and protect formulas and code                         |
| `translate/`    | pluggable interface for LLM‑based translation back‑ends                    |
| `glossary/`     | enforce glossary usage and do‑not‑translate (DNTR) lists                   |
| `refine/`       | routines for quality estimation and selective refinement of translations    |
| `render/`       | convert translated spans back into a PDF, preserving style                 |
| `eval/`         | utilities to assess layout fidelity, glossary adherence and translation quality |
| `cli.py`        | command‑line interface for running the pipeline on one or more documents    |

The `data/glossary/en_fr.yml` file holds an English↔French glossary used by the
translation stage.  Additional glossaries can be added as needed.

Detailed documentation for each module is contained in the `docs/` folder.

## License

The project is licensed under the **GNU Affero General Public License v3.0** (AGPL‑3.0).
This license allows anyone to study and modify the code but requires
derivative works to remain under the same license and gives credit to
the original authors.  It also ensures that if the software is used as
a service, the source code and modifications must be made available to
users.  See `LICENSE` for the full terms.

## Contact

This project was created by **TCHIENKOUA FRANCK‑DAVY** as part of a
research thesis.  For questions or collaboration, please reach out at
<aknk.v@pm.me>.

---

### A note on this repository

SciTrans‑LM is a work‑in‑progress.  Many modules include placeholders
(`NotImplementedError` or pass‑through stubs) and room for
experimentation.  When you make improvements—whether adding a
translation service, a layout detector, or a new evaluation metric—be
sure to document the rationale in `docs/METHOD.md` and create an
appropriate test in the `examples/` folder.  This way, your thesis
committee can trace each design decision and understand its impact.