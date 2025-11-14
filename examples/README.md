This directory is intentionally left empty to keep the repository
lightweight.  To test SciTrans‑LM, place a small PDF document here and
rename it `sample.pdf`.  You can then run:

```bash
python3 -m scitrans.cli --input examples/sample.pdf --output output.pdf
```

Alternatively, create your own subdirectories for different test
corpora.  Avoid committing large or copyrighted documents to the
repository.