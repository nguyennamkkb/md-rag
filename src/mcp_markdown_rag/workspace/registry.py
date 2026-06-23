import os
from pathlib import Path
from typing import Optional
from mcp_markdown_rag.models import WorkspaceInfo


class WorkspaceRegistry:
    def __init__(self, root: Path = Path.home() / ".mcp-markdown-rag" / "workspaces"):
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    def list_workspace_dirs(self) -> list[Path]:
        return [d for d in self.root.iterdir() if d.is_dir()]

    def workspace_exists(self, name: str) -> bool:
        return (self.root / name).exists()

    def get_workspace_dir(self, name: str) -> Path:
        return self.root / name

    def get_index_dir(self, name: str) -> Path:
        index_dir = self.root / name / "index"
        index_dir.mkdir(parents=True, exist_ok=True)
        return index_dir

    def get_config_path(self, name: str) -> Path:
        return self.root / name / "config.yaml"

    def get_workspace_info(self, name: str) -> Optional[WorkspaceInfo]:
        ws_dir = self.root / name
        if not ws_dir.exists():
            return None
        config_path = self.get_config_path(name)
        watch_paths = [name]
        if config_path.exists():
            import yaml
            with open(config_path) as f:
                data = yaml.safe_load(f) or {}
            ws_cfg = data.get("workspace", {})
            watch_cfg = data.get("watch", {})
            watch_paths = watch_cfg.get("paths", [name])
        else:
            ws_cfg = {}

        return WorkspaceInfo(
            name=name,
            display_name=ws_cfg.get("display_name", name),
            path=str(watch_paths[0]) if watch_paths else str(ws_dir),
            file_count=0,
            chunk_count=0,
            mode="hybrid",
        )
