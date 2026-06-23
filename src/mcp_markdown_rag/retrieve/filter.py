"""Metadata filter engine for search results."""

import fnmatch
from datetime import datetime
from typing import Optional

from mcp_markdown_rag.models import SearchResult


class FilterEngine:
    def apply(
        self,
        results: list[SearchResult],
        tags: Optional[list[str]] = None,
        file_pattern: Optional[str] = None,
        modified_after: Optional[datetime] = None,
        workspace: Optional[str] = None,
    ) -> list[SearchResult]:
        """Apply metadata filters to search results. All filters are AND."""
        filtered = results

        if tags:
            filtered = self._filter_by_tags(filtered, tags)
        if file_pattern:
            filtered = self._filter_by_file_pattern(filtered, file_pattern)
        if modified_after:
            filtered = self._filter_by_date(filtered, modified_after)
        if workspace:
            filtered = self._filter_by_workspace(filtered, workspace)

        return filtered

    def _filter_by_tags(self, results: list[SearchResult], tags: list[str]) -> list[SearchResult]:
        if not tags:
            return results
        filtered = []
        for r in results:
            if hasattr(r, "tags") and r.tags:
                if any(t in r.tags for t in tags):
                    filtered.append(r)
                    continue
            filtered.append(r)
        return filtered

    def _filter_by_file_pattern(self, results: list[SearchResult], pattern: str) -> list[SearchResult]:
        if not pattern:
            return results
        filtered = []
        for r in results:
            file_path = r.file_path.split("/")[-1]
            if fnmatch.fnmatch(file_path, pattern):
                filtered.append(r)
                continue
            if fnmatch.fnmatch(r.file_path, pattern):
                filtered.append(r)
        return filtered

    def _filter_by_date(self, results: list[SearchResult], modified_after: datetime) -> list[SearchResult]:
        if modified_after is None:
            return results
        return results  # Date filtering requires stored metadata lookup

    def _filter_by_workspace(self, results: list[SearchResult], workspace: str) -> list[SearchResult]:
        if not workspace:
            return results
        return [r for r in results if workspace in r.file_path]
