# Evaluation Plan

This document outlines how to evaluate **SciTrans‑LM**.  A clear and
repeatable evaluation is essential for measuring progress, comparing
against baselines, and justifying design choices in your thesis.

## 1. Datasets

Prepare a small suite of test documents reflecting the diversity of
scientific writing.  At a minimum include:

* **Journal articles** – PDF papers with formulas, tables and cross
  references.
* **Theses or technical reports** – longer documents with chapters,
  figures and footnotes.
* **Short DOCX documents** – to test the DOCX→PDF conversion path.

For each document, note the domain (e.g., physics, biology), length
and any known challenges (dense equations, many code snippets).

Place these documents in the `examples/` folder or reference their
paths in your evaluation scripts.  Avoid uploading copyrighted
materials to public repositories; use open‑access papers or your own
drafts instead.

## 2. Metrics

### 2.1 Layout Fidelity

Use the functions in `eval/layout.py` to compute two scores:

* **Bounding Box IoU** – For each translated span and its corresponding
  source span, compute the Intersection‑over‑Union (IoU):

  \[\mathrm{IoU}(A,B)=\frac{|A\cap B|}{|A\cup B|} \in [0,1]\]

  where \(A\) and \(B\) are the bounding boxes of the source and
  translated spans, respectively.  The overall score is the average
  IoU across all spans.

* **Style retention** – Calculate the percentage of spans whose
  bold/italic flags and font sizes match those of the original.  A
  high score indicates faithful reproduction of typographic emphasis.

These metrics quantify how well your rendering preserves the visual
structure of the original document.

### 2.2 Glossary Adherence

Evaluate terminology accuracy using `eval/terms.py`.  Compute:

* **Term coverage** – the fraction of glossary entries present in the
  source that are correctly realized in the translation.
* **DNTR preservation** – the fraction of do‑not‑translate terms
  correctly left unchanged.

Report these scores separately, since they reflect different aspects
of glossary control.

### 2.3 Translation Quality

For automatic assessment of translation quality:

* **COMETKiwi** – a reference‑free metric that correlates well with
  human judgments【684689106706236†L64-L69】.  It estimates adequacy and fluency based
  on a large pretrained model.  Use `eval/mt.py` to call it on each
  sentence and compute the mean and standard deviation.

* **chrF++** – a character n‑gram F‑score computed by sacrebleu.  When
  reference translations are available (e.g., for a small manually
  annotated subset), use this metric to quantify lexical
  similarity.

These scores complement each other: COMETKiwi does not require
references and captures meaning, while chrF++ is more sensitive to
surface variations but needs references.

## 3. Baselines

Compare SciTrans‑LM against at least two baselines:

1. **Plain LLM translation** – chunk the document into paragraphs or
   pages and translate via an LLM without layout preservation or
   glossary enforcement.  This measures how much you gain from
   span‑level processing and post‑processing.
2. **PDFMathTranslate** – Use the latest release of the PDFMathTranslate
   pipeline【50780818382437†L170-L188】 on the same documents.  Record its layout
   fidelity and translation scores.  Note any differences in
   supported languages or options.

Include a short qualitative analysis of errors each baseline makes
(e.g., lost formatting, mistranslated symbols) to motivate your
improvements.

## 4. Experimental Procedure

For each document in your test suite:

1. Run SciTrans‑LM with the chosen translator and glossary.
2. Run the baselines.
3. Compute the metrics above for each system.
4. Collect qualitative observations (screenshots of misaligned text,
   glossary failures, pronoun inconsistencies).

Summarize the results in tables and plots.  For example, create bar
charts of IoU and style retention scores or line plots comparing
COMETKiwi scores across pages.  Use your favourite plotting library
(matplotlib, seaborn) in a notebook or script.  Save the figures in
the `docs/` folder and reference them in your thesis.

## 5. Reporting

When writing the evaluation section of your thesis, clearly state:

* The documents used, their lengths and domains.
* The version of SciTrans‑LM and its configuration (e.g. translation
  back‑end, glossary file, refinement thresholds).
* The evaluation metrics and how they were computed.
* The baseline systems and how they were configured.
* The quantitative results (tables) and qualitative examples.

## 6. Results Template

To ensure your thesis contains a structured results section even
before experiments are complete, dedicate a section of your draft to
tables and figures summarizing the metrics above.  We recommend
including at least two tables:

| System              | IoU  | Style Ret. | Gloss. Cov. | DNTR Acc. | COMET | chrF++ |
|---------------------|------|------------|-------------|-----------|-------|--------|
| Plain LLM           | TBD  | TBD        | TBD         | TBD       | TBD   | TBD    |
| PDFMathTranslate    | TBD  | TBD        | TBD         | TBD       | TBD   | TBD    |
| **SciTrans‑LM (ours)** | TBD  | TBD        | TBD         | TBD       | TBD   | TBD    |

Replace “TBD” with your actual scores once experiments are complete.

Follow the table with one or more plots (e.g. bar charts) that
visualize key differences across systems.  Save the figures in the
`docs/` directory and reference them in your thesis.  If you produce
multiple configurations (e.g. with/without refinement or different
translators), add rows or separate tables accordingly.

At the end of this document, summarise observations: which system
performs best on which metric, where SciTrans‑LM gains the most, and
any trade‑offs (e.g. improved layout vs. longer runtime).  These
insights will guide your discussion chapter.

Leave space in your thesis draft to insert the actual numbers and
figures.  Once you run the experiments, update this document and
commit the results.