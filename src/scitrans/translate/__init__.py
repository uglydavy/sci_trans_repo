"""Translation subpackage initialization.

This package defines interfaces and concrete classes for converting
source language text to the target language.  All translators should
inherit from :class:`scitrans.translate.base.Translator` and
implement the :meth:`~scitrans.translate.base.Translator.translate_all`
method.

Currently available translators:

* :class:`scitrans.translate.dummy.DummyTranslator` – returns the
  input segments unchanged, useful for testing the pipeline.
* :class:`scitrans.translate.openai.OpenAITranslator` – stub
  demonstrating how to integrate an LLM via OpenAI's API (not
  implemented by default).

More translators (e.g. based on Hugging Face models or custom
NMT engines) can be added by creating new modules in this
subpackage and exposing them here.
"""

from .base import Translator  # noqa: F401
from . import dummy, openai  # noqa: F401

__all__ = ["Translator", "dummy", "openai"]