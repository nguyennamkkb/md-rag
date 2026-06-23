import fcntl
import os
import tempfile


class FileLock:
    def __init__(self, lock_path: str):
        self.lock_path = lock_path
        self._fd = None

    def acquire(self, timeout: float = 5.0) -> bool:
        lock_dir = os.path.dirname(self.lock_path)
        os.makedirs(lock_dir, exist_ok=True)
        self._fd = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o644)
        try:
            fcntl.flock(self._fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except (IOError, OSError):
            try:
                fcntl.flock(self._fd, fcntl.LOCK_EX)
                return True
            except (IOError, OSError):
                os.close(self._fd)
                self._fd = None
                return False

    def release(self) -> None:
        if self._fd is not None:
            try:
                fcntl.flock(self._fd, fcntl.LOCK_UN)
            except (IOError, OSError):
                pass
            os.close(self._fd)
            self._fd = None

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.release()
