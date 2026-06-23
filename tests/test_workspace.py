import tempfile
from pathlib import Path

import pytest

from mcp_markdown_rag.workspace.manager import WorkspaceManager


class TestWorkspaceManager:
    def setup_method(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp_dir.name) / "workspaces"
        self.manager = WorkspaceManager(self.root)

    def teardown_method(self):
        self.tmp_dir.cleanup()

    def test_add_creates_directory(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        info = self.manager.add("test-ws", str(src))
        assert info.name == "test-ws"
        assert (self.root / "test-ws").exists()
        assert (self.root / "test-ws" / "index").exists()
        assert (self.root / "test-ws" / "config.yaml").exists()

    def test_add_creates_config(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        self.manager.add("cfg-test", str(src))
        config_path = self.root / "cfg-test" / "config.yaml"
        assert config_path.exists()
        content = config_path.read_text()
        assert "cfg-test" in content
        assert str(src.resolve()) in content

    def test_list_returns_all(self):
        src1 = Path(self.tmp_dir.name) / "a"
        src2 = Path(self.tmp_dir.name) / "b"
        src1.mkdir()
        src2.mkdir()
        self.manager.add("ws-a", str(src1))
        self.manager.add("ws-b", str(src2))
        workspaces = self.manager.list()
        assert len(workspaces) == 2
        names = [w.name for w in workspaces]
        assert "ws-a" in names
        assert "ws-b" in names

    def test_use_sets_active(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        self.manager.add("active-ws", str(src))
        result = self.manager.use("active-ws")
        assert result == "active-ws"
        assert self.manager.get_active() == "active-ws"

    def test_use_nonexistent_raises(self):
        with pytest.raises(ValueError, match="not found"):
            self.manager.use("nonexistent")

    def test_info_returns_details(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        self.manager.add("info-ws", str(src))
        self.manager.use("info-ws")
        info = self.manager.info()
        assert info.name == "info-ws"
        assert str(src.resolve()) in info.path

    def test_info_with_name(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        self.manager.add("named-ws", str(src))
        info = self.manager.info("named-ws")
        assert info.name == "named-ws"

    def test_info_no_active_raises(self):
        with pytest.raises(ValueError, match="No active workspace"):
            self.manager.info()

    def test_remove_keeps_source(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        (src / "keep-me.txt").write_text("data")
        self.manager.add("removable", str(src))
        result = self.manager.remove("removable")
        assert result is True
        assert not (self.root / "removable").exists()
        assert (src / "keep-me.txt").exists()

    def test_remove_nonexistent_returns_false(self):
        result = self.manager.remove("nonexistent")
        assert result is False

    def test_get_active_returns_none_when_not_set(self):
        assert self.manager.get_active() is None

    def test_lock_acquire_release(self):
        src = Path(self.tmp_dir.name) / "src"
        src.mkdir()
        self.manager.add("lock-test", str(src))
        lock = self.manager.get_lock("lock-test")
        assert lock.acquire() is True
        lock.release()
