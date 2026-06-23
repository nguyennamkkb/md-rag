import os
import shutil
from pathlib import Path
from datetime import datetime
from typing import Optional
from mcp_markdown_rag.models import WorkspaceInfo
from mcp_markdown_rag.workspace.registry import WorkspaceRegistry
from mcp_markdown_rag.workspace.lock import FileLock


class WorkspaceManager:
    def __init__(self, root: Optional[Path] = None):
        if root is None:
            root = Path.home() / ".mcp-markdown-rag" / "workspaces"
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)
        self._active_file = root.parent / "active_workspace"
        self.registry = WorkspaceRegistry(root)

    def add(self, name: str, path: str, config_path: Optional[str] = None) -> WorkspaceInfo:
        ws_dir = self.registry.get_workspace_dir(name)
        ws_dir.mkdir(parents=True, exist_ok=True)
        index_dir = ws_dir / "index"
        index_dir.mkdir(exist_ok=True)

        cfg_file = self.registry.get_config_path(name)
        if not cfg_file.exists():
            config_content = self._default_config(name, path)
            cfg_file.write_text(config_content)
        elif config_path:
            src = Path(config_path)
            if src.exists():
                shutil.copy2(src, cfg_file)

        resolved_path = str(Path(path).expanduser().resolve())
        return WorkspaceInfo(
            name=name,
            display_name=name,
            path=resolved_path,
            created_at=datetime.now(),
        )

    def list(self) -> list[WorkspaceInfo]:
        workspaces = []
        for ws_dir in self.registry.list_workspace_dirs():
            info = self.registry.get_workspace_info(ws_dir.name)
            if info:
                workspaces.append(info)
        return sorted(workspaces, key=lambda w: w.name)

    def use(self, name: str) -> str:
        if not self.registry.workspace_exists(name):
            raise ValueError(f"Workspace '{name}' not found")
        self._active_file.parent.mkdir(parents=True, exist_ok=True)
        self._active_file.write_text(name)
        return name

    def get_active(self) -> Optional[str]:
        if self._active_file.exists():
            return self._active_file.read_text().strip()
        return None

    def info(self, name: Optional[str] = None) -> WorkspaceInfo:
        target = name or self.get_active()
        if not target:
            raise ValueError("No active workspace specified and no active workspace set")
        info = self.registry.get_workspace_info(target)
        if not info:
            raise ValueError(f"Workspace '{target}' not found")
        return info

    def remove(self, name: str, keep_source: bool = True) -> bool:
        ws_dir = self.registry.get_workspace_dir(name)
        if not ws_dir.exists():
            return False
        shutil.rmtree(ws_dir)
        active = self.get_active()
        if active == name:
            self._active_file.unlink(missing_ok=True)
        return True

    def get_lock(self, name: str) -> FileLock:
        lock_path = self.registry.get_workspace_dir(name) / "lock"
        return FileLock(str(lock_path))

    def _default_config(self, name: str, watch_path: str) -> str:
        resolved = str(Path(watch_path).expanduser().resolve())
        return f"""workspace:
  name: {name}
  display_name: {name}

watch:
  paths:
    - {resolved}
  patterns:
    - "*.md"
  ignore:
    - node_modules
    - .git

mode: hybrid
"""
