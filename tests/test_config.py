import tempfile
from pathlib import Path

from mcp_markdown_rag.config import Config, load_config


class TestConfig:
    def test_default_config(self):
        config = Config({})
        assert config.mode == "hybrid"
        assert config.max_tokens == 800
        assert config.min_tokens == 50
        assert config.overlap_tokens == 80
        assert config.split_on == ["##", "###"]

    def test_override_mode(self):
        config = Config({"mode": "bm25_only"})
        assert config.mode == "bm25_only"

    def test_override_chunking(self):
        config = Config({"chunking": {"max_tokens": 500}})
        assert config.max_tokens == 500
        assert config.min_tokens == 50

    def test_nested_merge(self):
        config = Config(
            {
                "chunking": {
                    "max_tokens": 1000,
                    "split_on": ["#"],
                }
            }
        )
        assert config.max_tokens == 1000
        assert config.split_on == ["#"]
        assert config.min_tokens == 50
        assert config.overlap_tokens == 80

    def test_load_from_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_path = Path(tmp) / "test_config.yaml"
            config_path.write_text("mode: bm25_only\nchunking:\n  max_tokens: 300\n")
            config = load_config([str(config_path)])
            assert config.mode == "bm25_only"
            assert config.max_tokens == 300

    def test_load_multiple_files_merge(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.yaml"
            override = Path(tmp) / "override.yaml"
            base.write_text("mode: hybrid\nchunking:\n  max_tokens: 800\n")
            override.write_text("chunking:\n  max_tokens: 600\n")
            config = load_config([str(base), str(override)])
            assert config.mode == "hybrid"
            assert config.max_tokens == 600

    def test_retrieval_config(self):
        config = Config(
            {
                "retrieval": {
                    "top_k": 30,
                    "bm25_top_k": 15,
                    "rrf_k": 50,
                }
            }
        )
        assert config.retrieval.get("top_k") == 30
        assert config.retrieval.get("bm25_top_k") == 15
        assert config.retrieval.get("rrf_k") == 50

    def test_graph_config(self):
        config = Config({"graph": {"enabled": False, "max_hops": 2}})
        assert config.graph.get("enabled") is False
        assert config.graph.get("max_hops") == 2
