"""Query expansion with glossary and synonyms."""

import re
from typing import Optional


class QueryExpander:
    def __init__(self, glossary: Optional[dict[str, str]] = None, synonyms: Optional[dict[str, list[str]]] = None):
        self.glossary = glossary or {}
        self.synonyms = synonyms or {}
        self._build_reverse_map()

    def _build_reverse_map(self):
        self._reverse_map: dict[str, str] = {}
        for key, vals in self.synonyms.items():
            key_lower = key.lower()
            self._reverse_map[key_lower] = key
            for v in vals:
                self._reverse_map[v.lower()] = key

    def expand(self, query: str) -> str:
        """Expand a query with glossary + synonyms."""
        if not query.strip():
            return query

        tokens = self._tokenize(query)
        expanded = set()
        original_tokens = set()

        for token in tokens:
            original_tokens.add(token)
            expanded.add(token)

            token_upper = token.upper()
            if token_upper in self.glossary:
                expanded.add(self.glossary[token_upper])
                for w in self.glossary[token_upper].split():
                    expanded.add(w)

            parts = re.split(r"[-_]", token_upper)
            for part in parts:
                if part in self.glossary:
                    expanded.add(self.glossary[part])
                    for w in self.glossary[part].split():
                        expanded.add(w)

            token_lower = token.lower()
            if token_lower in self._reverse_map:
                key = self._reverse_map[token_lower]
                expanded.add(key)
                if key in self.synonyms:
                    for syn in self.synonyms[key]:
                        expanded.add(syn)
                        for w in syn.split():
                            expanded.add(w)

        return " ".join(sorted(expanded, key=len, reverse=True))

    def _tokenize(self, text: str) -> list[str]:
        return [t for t in re.split(r"[\s,;:.!?()\[\]{}]+", text) if t]
