"""Comprehensive edge case tests for Config loader."""

from mcp_markdown_rag.config import Config, load_config


class TestConfigEdgeCases:
    def test_empty_config(self):
        config = Config({})
        assert config.mode == "hybrid"
        assert config.max_tokens == 800

    def test_partial_override(self):
        config = Config({"mode": "bm25_only"})
        assert config.mode == "bm25_only"
        assert config.max_tokens == 800

    def test_nested_merge_deep(self):
        config = Config({"chunking": {"max_tokens": 500, "preserve": {"code_blocks": False}}})
        assert config.max_tokens == 500
        assert config.chunking["preserve"]["code_blocks"] is False
        assert config.chunking["preserve"]["tables"] is True

    def test_retrieval_defaults(self):
        config = Config({})
        r = config.retrieval
        assert r["rrf_k"] == 60
        assert r["vector_weight"] == 0.6
        assert r["bm25_weight"] == 0.4

    def test_graph_defaults(self):
        config = Config({})
        g = config.graph
        assert g["enabled"] is True
        assert g["max_hops"] == 1

    def test_unknown_keys_preserved(self):
        config = Config({"custom_key": "custom_value", "nested": {"inner": 42}})
        assert config.get("custom_key") == "custom_value"
        assert config.get("nested") == {"inner": 42}

    def test_load_nonexistent_file_uses_defaults(self):
        config = load_config(["/nonexistent/path/config.yaml"])
        assert config.mode == "hybrid"

    def test_load_multiple_files_with_gap(self, tmp_path):
        a = tmp_path / "a.yaml"
        c = tmp_path / "c.yaml"
        a.write_text("mode: bm25_only\nchunking:\n  max_tokens: 300\n")
        c.write_text("graph:\n  max_hops: 2\n")
        config = load_config([str(a), "/nonexistent/b.yaml", str(c)])
        assert config.mode == "bm25_only"
        assert config.max_tokens == 300
        assert config.graph["max_hops"] == 2

    def test_boolean_values(self):
        config = Config({"graph": {"enabled": False}})
        assert config.graph["enabled"] is False

    def test_integer_chunking_values(self):
        config = Config({"chunking": {"max_tokens": 100, "min_tokens": 10}})
        assert config.max_tokens == 100
        assert config.min_tokens == 10

    def test_override_with_empty_dict(self):
        config = Config({"chunking": {}})
        assert config.max_tokens == 800
        assert config.min_tokens == 50
