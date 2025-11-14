"""Top‑level package for the SciTrans‑LM project.

Importing this module marks the `scitrans` directory as a Python
package and defines high‑level metadata.  When you import
`scitrans`, you can access subpackages (ingest, classify, etc.) via
their namespaces.  We keep this file minimal to avoid side effects
during import.
"""

__all__ = [
    "ingest",
    "classify",
    "translate",
    "glossary",
    "refine",
    "render",
    "eval",
]

__version__ = "0.1.0"