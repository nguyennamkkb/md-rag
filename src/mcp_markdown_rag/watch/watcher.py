import logging
from pathlib import Path
from threading import Lock

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from mcp_markdown_rag.ingest.indexer import Indexer
from mcp_markdown_rag.watch.debouncer import Debouncer

logger = logging.getLogger(__name__)


class MarkdownFileHandler(FileSystemEventHandler):
    def __init__(self, indexer: Indexer, debouncer: Debouncer):
        self.indexer = indexer
        self.debouncer = debouncer

    def on_created(self, event) -> None:
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "index")

    def on_modified(self, event) -> None:
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "reindex")

    def on_deleted(self, event) -> None:
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "remove")

    def on_moved(self, event) -> None:
        if event.is_directory:
            return
        if event.src_path.endswith(".md"):
            self.debouncer.add_task(Path(event.src_path), "remove")
        if event.dest_path.endswith(".md"):
            self.debouncer.add_task(Path(event.dest_path), "index")


class MarkdownWatcher:
    def __init__(
        self,
        watch_dir: Path,
        indexer: Indexer,
        debounce_seconds: float = 2.0,
    ):
        self.watch_dir = watch_dir
        self.indexer = indexer
        self.indexer_lock = Lock()
        self.debouncer = Debouncer(
            callback=self._process_task,
            delay=debounce_seconds,
        )
        self.observer = Observer()
        self.handler = MarkdownFileHandler(indexer, self.debouncer)
        self._running = False
        self._started = False

    def start(self) -> None:
        if self._started:
            return
        if not self.watch_dir.is_dir():
            raise NotADirectoryError(f"Watch path does not exist: {self.watch_dir}")
        self.observer.schedule(self.handler, str(self.watch_dir), recursive=True)
        self.observer.start()
        self.debouncer.start()
        self._running = True
        self._started = True

    def stop(self) -> None:
        if not self._started:
            return
        self.observer.stop()
        self.observer.join(timeout=5)
        self.debouncer.stop()
        self._running = False

    @property
    def is_running(self) -> bool:
        return self._running

    def _process_task(self, file_path: Path, action: str) -> None:
        try:
            with self.indexer_lock:
                if action in ("index", "reindex"):
                    status = self.indexer.index_file(file_path)
                    if status.success:
                        logger.info("✓ %s: %s (%d chunks)", action, file_path.name, status.chunks_added)
                    else:
                        logger.error("✗ %s: %s - %s", action, file_path.name, status.error)
                elif action == "remove":
                    self.indexer.remove_file(str(file_path))
                    logger.info("✓ removed: %s", file_path.name)
        except Exception as e:
            logger.error("Failed to %s %s: %s", action, file_path.name, e)
