import os
from pathlib import Path
from typing import Optional

import yaml

CONFIG_ENV_VAR = "MCP_MD_RAG_CONFIG"
GLOBAL_CONFIG_PATH = Path.home() / ".mcp-markdown-rag" / "config.yaml"

DEFAULT_CONFIG = {
    "mode": "hybrid",
    "chunking": {
        "max_tokens": 800,
        "min_tokens": 50,
        "overlap_tokens": 80,
        "split_on": ["##", "###"],
        "preserve": {
            "code_blocks": True,
            "tables": True,
            "callouts": True,
        },
    },
    "retrieval": {
        "top_k": 20,
        "bm25_top_k": 20,
        "rrf_k": 60,
        "vector_weight": 0.6,
        "bm25_weight": 0.4,
    },
    "graph": {
        "enabled": True,
        "max_hops": 1,
        "decay": 0.5,
    },
}


class Config:
    def __init__(self, data: dict):
        self.data = Config._merge(DEFAULT_CONFIG, data)

    @staticmethod
    def _merge(base: dict, override: dict) -> dict:
        result = base.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = Config._merge(result[key], value)
            else:
                result[key] = value
        return result

    @property
    def mode(self) -> str:
        return self.data.get("mode", "hybrid")

    @property
    def chunking(self) -> dict:
        return self.data.get("chunking", {})

    @property
    def retrieval(self) -> dict:
        return self.data.get("retrieval", {})

    @property
    def graph(self) -> dict:
        return self.data.get("graph", {})

    @property
    def max_tokens(self) -> int:
        return self.chunking.get("max_tokens", 800)

    @property
    def min_tokens(self) -> int:
        return self.chunking.get("min_tokens", 50)

    @property
    def overlap_tokens(self) -> int:
        return self.chunking.get("overlap_tokens", 80)

    @property
    def split_on(self) -> list[str]:
        return self.chunking.get("split_on", ["##", "###"])

    def get(self, key: str, default=None):
        return self.data.get(key, default)


def load_config(paths: Optional[list[str]] = None) -> Config:
    config_data: dict = {}

    env_config = os.environ.get(CONFIG_ENV_VAR)
    if env_config:
        env_path = Path(env_config)
        if env_path.exists():
            with open(env_path) as f:
                config_data = yaml.safe_load(f) or {}

    if GLOBAL_CONFIG_PATH.exists():
        with open(GLOBAL_CONFIG_PATH) as f:
            global_data = yaml.safe_load(f) or {}
        config_data = Config._merge(global_data, config_data)

    if paths:
        for path in paths:
            p = Path(path)
            if p.exists():
                with open(p) as f:
                    path_data = yaml.safe_load(f) or {}
                config_data = Config._merge(config_data, path_data)

    return Config(config_data)
