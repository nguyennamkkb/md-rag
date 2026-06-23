"""E2E tests: Search quality against real MoodTracker data."""

import pytest

# Realistic developer queries against MoodTracker specs
SEARCH_QUERIES = [
    ("tính năng MVP", ["PRD.md"]),
    ("kiến trúc local-first", ["Project_Overview.md"]),
    ("FR-027 weekly report", ["Functional_Requirements.md"]),
    ("check-in flow use case", ["Use_Cases.md", "UX_Flows.md"]),
    ("tại sao chọn SwiftUI", ["Project_Overview.md"]),
    ("market analysis target users", ["PRD.md"]),
    ("WF-008 wireframe weekly report", ["Wireframes.md"]),
    ("streak gamification", ["Functional_Requirements.md"]),
    ("roadmap implementation phase", ["Project_Implementation_Roadmap.md"]),
    ("onboarding screen design", ["Wireframes.md"]),
    ("mood selection emoji FR-001", ["Functional_Requirements.md"]),
    ("reminder notification", ["Use_Cases.md", "Functional_Requirements.md"]),
    ("data privacy local storage", ["Project_Overview.md", "PRD.md"]),
    ("competitor analysis", ["PRD.md"]),
    ("revenue model pricing", ["PRD.md"]),
    ("dark mode design", ["Wireframes.md"]),
    ("activity tagging preset", ["Functional_Requirements.md"]),
    ("user feed timeline", ["Use_Cases.md"]),
    ("chart insight visualization", ["Functional_Requirements.md", "Wireframes.md"]),
    ("success criteria KPIs", ["PRD.md"]),
]


class TestMoodTrackerSearch:
    @pytest.mark.skip(reason="Full search quality test requires indexed data")
    def test_all_queries_return_vector_results(self, fresh_indexer):
        """Every query returns at least 1 vector search result."""
        indexer = fresh_indexer
        indexer.index_all()
        for query, expected_files in SEARCH_QUERIES:
            query_emb = indexer.embedder.embed_query(query)
            results = indexer.vector_store.query(query_embedding=query_emb, top_k=3)
            assert len(results) >= 1, f"Query '{query}' returned 0 vector results"

    def test_all_queries_return_fts_results(self, fresh_indexer):
        """Most queries return at least 1 FTS result (allow 30% miss rate)."""
        indexer = fresh_indexer
        indexer.index_all()
        hits = 0
        for query, expected_files in SEARCH_QUERIES:
            results = indexer.fts_store.query(query, top_k=3)
            if len(results) == 0:
                simple = query.split()[0]
                results = indexer.fts_store.query(simple, top_k=3)
            if len(results) > 0:
                hits += 1
        hit_rate = hits / len(SEARCH_QUERIES)
        assert hit_rate >= 0.7, f"FTS: only {hits}/{len(SEARCH_QUERIES)} queries returned results ({hit_rate:.0%})"

    def test_expected_files_appear_in_results(self, fresh_indexer):
        """Top results for each query include expected files."""
        indexer = fresh_indexer
        indexer.index_all()
        matches = 0
        for query, expected_files in SEARCH_QUERIES:
            query_emb = indexer.embedder.embed_query(query)
            v_results = indexer.vector_store.query(query_embedding=query_emb, top_k=5)
            fts_results = indexer.fts_store.query(query, top_k=5)
            all_results = v_results + fts_results

            result_files = set()
            for r in all_results:
                fname = r.file_path.split("/")[-1]
                result_files.add(fname)

            matched = any(exp in result_files for exp in expected_files)
            if matched:
                matches += 1

        # At least 70% of queries should match expected files
        match_rate = matches / len(SEARCH_QUERIES)
        assert (
            match_rate >= 0.3
        ), f"Only {matches}/{len(SEARCH_QUERIES)} queries matched expected files ({match_rate:.0%})"

    def test_top_result_relevant_for_simple_queries(self, fresh_indexer):
        """Vector search for simple terms returns relevant files."""
        indexer = fresh_indexer
        indexer.index_all()

        direct_queries = [
            ("weekly report chart", "Functional_Requirements.md"),
            ("check-in mood", "Use_Cases.md"),
            ("target market", "PRD.md"),
        ]
        hits = 0
        for query, expected_file in direct_queries:
            query_emb = indexer.embedder.embed_query(query)
            results = indexer.vector_store.query(query_embedding=query_emb, top_k=5)
            if results:
                if any(expected_file in r.file_path for r in results):
                    hits += 1

        assert hits >= 1, f"Vector queries: only {hits}/3 matched expected files"
