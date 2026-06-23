import sys
import threading
import time
from pathlib import Path
from typing import Callable, Optional


class Debouncer:
    def __init__(self, callback: Callable[[Path, str], None], delay: float = 2.0):
        self.callback = callback
        self.delay = delay
        self._pending: dict[Path, tuple[str, float]] = {}
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def add_task(self, file_path: Path, action: str) -> None:
        with self._lock:
            self._pending[file_path] = (action, time.time())

    def start(self) -> None:
        if self._thread is not None:
            return
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=5)
            self._thread = None

    def _run(self) -> None:
        while not self._stop.is_set():
            time.sleep(0.5)
            self._process_pending()

    def _process_pending(self) -> None:
        now = time.time()
        to_process: list[tuple[Path, str]] = []
        with self._lock:
            for file_path, (action, ts) in list(self._pending.items()):
                if now - ts >= self.delay:
                    to_process.append((file_path, action))
                    del self._pending[file_path]
        for file_path, action in to_process:
            try:
                self.callback(file_path, action)
            except Exception as e:
                print(f"Error processing {file_path}: {e}", file=sys.stderr)
