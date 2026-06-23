"""Tests for retrieval pipeline: hybrid search, query expander, graph expander, reranker, filter."""

from mcp_markdown_rag.models import SearchResult
from mcp_markdown_rag.retrieve.filter import FilterEngine
from mcp_markdown_rag.retrieve.query_expander import QueryExpander


class TestQueryExpander:
    def test_glossary_expansion(self):
        qe = QueryExpander(glossary={"FR": "Functional Requirement"})
        expanded = qe.expand("FR-027")
        assert "FR" in expanded
        parts = expanded.split()
        assert any("Functional" in p or "Requirement" in p for p in parts)

    def test_synonym_expansion(self):
        qe = QueryExpander(synonyms={"mood": ["emotion", "feeling", "cảm xúc"]})
        expanded = qe.expand("mood tracking")
        assert "mood" in expanded
        assert "emotion" in expanded or "cảm xúc" in expanded

    def test_empty_query(self):
        qe = QueryExpander()
        assert qe.expand("") == ""

    def test_no_glossary_synonyms(self):
        qe = QueryExpander()
        result = qe.expand("hello world")
        assert "hello" in result
        assert "world" in result

    def test_case_insensitive_synonym(self):
        qe = QueryExpander(synonyms={"Mood": ["Emotion"]})
        expanded = qe.expand("mood")
        assert "Emotion" in expanded or "emotion" in expanded.lower()


class TestFilterEngine:
    def test_empty_filters(self):
        fe = FilterEngine()
        results = [SearchResult(chunk_id="1", file_path="/a.md")]
        assert fe.apply(results) == results

    def test_file_pattern_filter(self):
        fe = FilterEngine()
        results = [
            SearchResult(chunk_id="1", file_path="/docs/PRD.md"),
            SearchResult(chunk_id="2", file_path="/docs/FR.md"),
        ]
        filtered = fe.apply(results, file_pattern="PRD*")
        assert len(filtered) == 1
        assert filtered[0].chunk_id == "1"

    def test_file_pattern_no_match(self):
        fe = FilterEngine()
        results = [SearchResult(chunk_id="1", file_path="/docs/PRD.md")]
        filtered = fe.apply(results, file_pattern="*.txt")
        assert len(filtered) == 0

    def test_workspace_filter(self):
        fe = FilterEngine()
        results = [
            SearchResult(chunk_id="1", file_path="/ws1/docs/a.md"),
            SearchResult(chunk_id="2", file_path="/ws2/docs/b.md"),
        ]
        filtered = fe.apply(results, workspace="ws1")
        assert len(filtered) == 1
        assert filtered[0].chunk_id == "1"

    def test_all_filters_empty_results(self):
        fe = FilterEngine()
        results = [SearchResult(chunk_id="1", file_path="/docs/PRD.md")]
        filtered = fe.apply(results, file_pattern="*.txt", workspace="nonexistent")
        assert len(filtered) == 0


class TestRetrieverModules:
    def test_hybrid_importable(self):
        from mcp_markdown_rag.retrieve.hybrid import HybridSearcher

        assert HybridSearcher is not None

    def test_graph_expander_importable(self):
        from mcp_markdown_rag.retrieve.graph_expander import GraphExpander

        assert GraphExpander is not None

    def test_reranker_importable(self):
        from mcp_markdown_rag.retrieve.reranker import CrossEncoderReranker

        assert CrossEncoderReranker is not None

    def test_retriever_importable(self):
        from mcp_markdown_rag.retrieve.retriever import Retriever

        assert Retriever is not None

    def test_all_modules_import(self):
        from mcp_markdown_rag.retrieve import filter as filter_module
        from mcp_markdown_rag.retrieve import graph_expander, hybrid, query_expander, reranker, retriever

        assert all(m is not None for m in [hybrid, query_expander, graph_expander, reranker, filter_module, retriever])


class TestServerModule:
    def test_server_import(self):
        from mcp_markdown_rag.server import mcp

        assert mcp is not None

    def test_server_tools_registered(self):
        from mcp_markdown_rag.server import mcp

        tool_names = list(mcp._tool_manager._tools.keys())
        assert "search_markdown" in tool_names
        assert "get_markdown_file" in tool_names
        assert "workspace_list" in tool_names
        assert "get_markdown_section" in tool_names
        assert "list_markdown_files" in tool_names
        assert "get_project_summary" in tool_names
        assert "reindex" in tool_names

    def test_server_resources_registered(self):
        from mcp_markdown_rag.server import mcp

        resource_templates = mcp._resource_manager._templates
        assert len(resource_templates) >= 1

    def test_server_prompts_exist(self):
        from mcp_markdown_rag.server import mcp

        assert "project_context" in mcp._prompt_manager._prompts
