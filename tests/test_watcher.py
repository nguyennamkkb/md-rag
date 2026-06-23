"""Tests for MarkdownFileHandler and related event handling."""

from pathlib import Path
from unittest.mock import MagicMock, Mock

import pytest

from mcp_markdown_rag.watch.debouncer import Debouncer
from mcp_markdown_rag.watch.watcher import MarkdownFileHandler, MarkdownWatcher


class TestMarkdownFileHandler:
    @pytest.fixture
    def handler(self):
        mock_indexer = Mock()
        mock_debouncer = Mock(spec=Debouncer)
        return MarkdownFileHandler(mock_indexer, mock_debouncer)

    def create_mock_event(self, src_path=None, dest_path=None, is_directory=False):
        event = MagicMock()
        event.is_directory = is_directory
        event.src_path = src_path or "/path/to/file.md"
        event.dest_path = dest_path
        return event

    def test_on_created_md_file(self, handler):
        event = self.create_mock_event(src_path="/docs/test.md")
        handler.on_created(event)
        handler.debouncer.add_task.assert_called_once()

    def test_on_created_directory_ignored(self, handler):
        event = self.create_mock_event(src_path="/docs", is_directory=True)
        handler.on_created(event)
        handler.debouncer.add_task.assert_not_called()

    def test_on_created_non_md_ignored(self, handler):
        event = self.create_mock_event(src_path="/docs/file.txt")
        handler.on_created(event)
        handler.debouncer.add_task.assert_not_called()

    def test_on_modified_md_file(self, handler):
        event = self.create_mock_event(src_path="/docs/test.md")
        handler.on_modified(event)
        handler.debouncer.add_task.assert_called_once()

    def test_on_modified_non_md_ignored(self, handler):
        event = self.create_mock_event(src_path="/docs/file.py")
        handler.on_modified(event)
        handler.debouncer.add_task.assert_not_called()

    def test_on_deleted_md_file(self, handler):
        event = self.create_mock_event(src_path="/docs/test.md")
        handler.on_deleted(event)
        handler.debouncer.add_task.assert_called_once()

    def test_on_deleted_non_md_ignored(self, handler):
        event = self.create_mock_event(src_path="/docs/data.json")
        handler.on_deleted(event)
        handler.debouncer.add_task.assert_not_called()

    def test_on_moved_md_to_md(self, handler):
        event = self.create_mock_event(src_path="/docs/old.md", dest_path="/docs/new.md")
        handler.on_moved(event)
        assert handler.debouncer.add_task.call_count == 2

    def test_on_moved_md_to_non_md(self, handler):
        event = self.create_mock_event(src_path="/docs/old.md", dest_path="/docs/old.txt")
        handler.on_moved(event)
        handler.debouncer.add_task.assert_called_once()

    def test_on_moved_non_md_to_md(self, handler):
        event = self.create_mock_event(src_path="/docs/old.txt", dest_path="/docs/new.md")
        handler.on_moved(event)
        handler.debouncer.add_task.assert_called_once()

    def test_on_moved_directory_ignored(self, handler):
        event = self.create_mock_event(src_path="/docs/old_dir", dest_path="/docs/new_dir", is_directory=True)
        handler.on_moved(event)
        handler.debouncer.add_task.assert_not_called()


class TestMarkdownWatcherInit:
    def test_init_creates_observer(self, tmp_path):
        mock_indexer = Mock()
        watcher = MarkdownWatcher(tmp_path, mock_indexer)
        assert watcher.watch_dir == tmp_path
        assert watcher.observer is not None
        assert not watcher._started
        assert not watcher._running

    def test_start_existing_directory(self, tmp_path):
        (tmp_path / "doc.md").write_text("# test")
        mock_indexer = Mock()
        watcher = MarkdownWatcher(tmp_path, mock_indexer)
        watcher.start()
        assert watcher._started
        assert watcher._running
        watcher.stop()

    def test_start_nonexistent_directory_raises(self):
        mock_indexer = Mock()
        watcher = MarkdownWatcher(Path("/nonexistent/path"), mock_indexer)
        with pytest.raises(NotADirectoryError):
            watcher.start()

    def test_double_start_is_noop(self, tmp_path):
        mock_indexer = Mock()
        watcher = MarkdownWatcher(tmp_path, mock_indexer)
        watcher.start()
        watcher.start()  # Second call should not raise
        watcher.stop()

    def test_stop_before_start(self, tmp_path):
        mock_indexer = Mock()
        watcher = MarkdownWatcher(tmp_path, mock_indexer)
        watcher.stop()  # Should not raise

    def test_is_running_property(self, tmp_path):
        mock_indexer = Mock()
        watcher = MarkdownWatcher(tmp_path, mock_indexer)
        assert not watcher.is_running
        watcher.start()
        assert watcher.is_running
        watcher.stop()
        assert not watcher.is_running
