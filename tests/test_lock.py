"""Edge case tests for FileLock."""

from mcp_markdown_rag.workspace.lock import FileLock


class TestFileLockEdgeCases:
    def test_acquire_and_release(self, tmp_path):
        lock = FileLock(str(tmp_path / "test.lock"))
        assert lock.acquire() is True
        lock.release()

    def test_acquire_twice_same_process(self, tmp_path):
        lock = FileLock(str(tmp_path / "test.lock"))
        assert lock.acquire() is True
        lock.release()
        assert lock.acquire() is True
        lock.release()

    def test_context_manager(self, tmp_path):
        lock = FileLock(str(tmp_path / "ctx.lock"))
        with lock:
            assert True  # Should not raise

    def test_context_manager_releases(self, tmp_path):
        lock = FileLock(str(tmp_path / "ctx2.lock"))
        with lock:
            pass
        assert lock._fd is None

    def test_release_without_acquire(self, tmp_path):
        lock = FileLock(str(tmp_path / "noop.lock"))
        lock.release()  # Should not raise

    def test_lock_file_created(self, tmp_path):
        lock_path = tmp_path / "file.lock"
        lock = FileLock(str(lock_path))
        lock.acquire()
        assert lock_path.exists()
        lock.release()

    def test_multiple_locks_different_files(self, tmp_path):
        lock1 = FileLock(str(tmp_path / "a.lock"))
        lock2 = FileLock(str(tmp_path / "b.lock"))
        assert lock1.acquire() is True
        assert lock2.acquire() is True
        lock1.release()
        lock2.release()

    def test_release_multiple_times(self, tmp_path):
        lock = FileLock(str(tmp_path / "multi.lock"))
        lock.acquire()
        lock.release()
        lock.release()  # Should not raise

    def test_acquire_release_cycle_many(self, tmp_path):
        lock = FileLock(str(tmp_path / "cycle.lock"))
        for _ in range(100):
            assert lock.acquire() is True
            lock.release()

    def test_lock_path_with_spaces(self, tmp_path):
        spaced_dir = tmp_path / "my locks"
        spaced_dir.mkdir(exist_ok=True)
        lock = FileLock(str(spaced_dir / "test.lock"))
        assert lock.acquire() is True
        lock.release()
