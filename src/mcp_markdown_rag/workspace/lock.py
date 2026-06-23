import fcntl
import os
from typing import Optional


class FileLock:
    def __init__(self, lock_path: str):
        self.lock_path = lock_path
        self._fd: Optional[int] = None

    def acquire(self, timeout: float = 5.0) -> bool:
        lock_dir = os.path.dirname(self.lock_path)
        os.makedirs(lock_dir, exist_ok=True)
        try:
            fd = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o644)
        except OSError:
            return False
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self._fd = fd
            return True
        except OSError:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX)
                self._fd = fd
                return True
            except OSError:
                os.close(fd)
                return False

    def release(self) -> None:
        fd = self._fd
        if fd is not None:
            try:
                fcntl.flock(fd, fcntl.LOCK_UN)
            except OSError:
                pass
            os.close(fd)
            self._fd = None

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.release()
