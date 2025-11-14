"""Placeholder translator using OpenAI's API.

This module illustrates how you might implement a translator that
calls OpenAI’s ChatGPT or GPT‑4 API for document translation.  To
use this module, you must install the `openai` Python package and
set an API key via environment variables or configuration.  For
the purposes of this project template, the class below raises
`NotImplementedError`.
"""

from __future__ import annotations

from typing import Iterable, List

from .base import Translator


class OpenAITranslator(Translator):
    """Translate text segments using an OpenAI LLM.

    Args:
        model: Name of the OpenAI model to use (e.g., "gpt-4").
        temperature: Sampling temperature for text generation.

    Note:
        In a full implementation you might also accept a glossary
        dictionary mapping source terms to desired target terms and
        incorporate it into your prompts.
    """

    def __init__(self, model: str = "gpt-4", temperature: float = 0.0) -> None:
        super().__init__()
        self.model = model
        self.temperature = temperature
        # In a full implementation you might also load your OpenAI API key here.

    def translate_all(self, segments: Iterable[str]) -> List[str]:
        """Translate a sequence of segments via the OpenAI API.

        This method is a stub.  To implement it, iterate over the
        input segments (possibly batching them) and call
        ``openai.ChatCompletion.create`` with an appropriate system
        prompt instructing the model to translate the text while
        obeying glossary constraints and preserving context.  See
        OpenAI’s documentation for details.

        Raises:
            NotImplementedError: Always, as the method is not yet
            implemented.
        """
        raise NotImplementedError(
            "OpenAITranslator.translate_all is not implemented. Please "
            "provide an implementation that calls the OpenAI API or another service."
        )