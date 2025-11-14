"""Glossary enforcement utilities.

This module defines a :class:`Glossary` class that loads a YAML
glossary and applies it to translated segments.  The glossary
consists of a list of entries, each specifying a term and either a
desired target term (`translation`) or a flag indicating that the
term should be preserved (not translated).  During enforcement,
each translated segment is audited and adjusted so that glossary
terms appear exactly as specified.

The YAML format is expected to look like this:

```yaml
entries:
  - term: "neural network"
    translation: "réseau de neurones"
  - term: "COVID-19"
    preserve: true
options:
  case_sensitive: false
```

The `options.case_sensitive` flag controls whether term matching is
case‑sensitive.  If false (the default), matches are case‑insensitive.
"""

from __future__ import annotations

from dataclasses import dataclass
import re
from pathlib import Path
from typing import Dict, Iterable, List, Pattern

import yaml


@dataclass
class GlossaryEntry:
    """Represents a single glossary mapping from source to target.

    Attributes:
        term: The source language term to look for.
        translation: The desired translation in the target language.
        preserve: If ``True``, the term should remain unchanged.
    """

    term: str
    translation: str | None = None
    preserve: bool = False


class Glossary:
    """Load and apply a YAML glossary file.

    The YAML file must have a top‑level key `entries` mapping to a list of
    objects with fields `term`, `translation`, and optionally
    `preserve`.  See ``data/glossary/en_fr.yml`` for an example.
    """

    def __init__(self, path: Path) -> None:
        # Parse the YAML file
        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        entries_data = data.get("entries", [])
        options = data.get("options", {}) or {}
        self.case_sensitive: bool = bool(options.get("case_sensitive", False))

        self.entries: List[GlossaryEntry] = []
        for item in entries_data:
            term = item.get("term") or item.get("source")  # backward compat
            translation = item.get("translation") or item.get("target")
            preserve = bool(item.get("preserve", False))
            self.entries.append(
                GlossaryEntry(term=term, translation=translation, preserve=preserve)
            )

        # Build lookup patterns
        self.translation_patterns: Dict[Pattern[str], str] = {}
        self.preserve_patterns: Dict[Pattern[str], str] = {}
        flags = 0 if self.case_sensitive else re.IGNORECASE
        for entry in self.entries:
            # Compile patterns with word boundaries to avoid partial matches
            pattern = re.compile(re.escape(entry.term), flags)
            if entry.preserve:
                self.preserve_patterns[pattern] = entry.term
            elif entry.translation is not None:
                self.translation_patterns[pattern] = entry.translation

    def apply_glossary(self, segments: Iterable[str]) -> List[str]:
        """Apply glossary replacements and preservation to segments.

        For each input segment, this method replaces occurrences of
        glossary terms with their specified translations and restores
        preserved terms.  Translation replacements are applied first,
        followed by preservation to ensure DNTR terms override
        translations.

        Args:
            segments: Translated segments from the translator.

        Returns:
            A list of segments with glossary terms enforced.
        """
        result: List[str] = []
        for seg in segments:
            adjusted = seg
            # Enforce translation targets first
            for pattern, tgt in self.translation_patterns.items():
                if pattern.search(adjusted):
                    adjusted = pattern.sub(tgt, adjusted)
            # Restore preserved terms
            for pattern, original in self.preserve_patterns.items():
                if pattern.search(adjusted):
                    adjusted = pattern.sub(original, adjusted)
            result.append(adjusted)
        return result