import time
from pathlib import Path

from mcp_markdown_rag.watch.debouncer import Debouncer


class TestDebouncer:
    def test_add_task_and_process(self):
        results = []

        def callback(path, action):
            results.append((path, action))

        debouncer = Debouncer(callback, delay=0.1)
        debouncer.start()
        debouncer.add_task(Path("/test.md"), "index")
        time.sleep(0.3)
        debouncer.stop()
        assert len(results) == 1
        assert results[0][0] == Path("/test.md")
        assert results[0][1] == "index"

    def test_debounce_same_file(self):
        results = []

        def callback(path, action):
            results.append((path, action))

        debouncer = Debouncer(callback, delay=0.1)
        debouncer.start()
        debouncer.add_task(Path("/test.md"), "index")
        debouncer.add_task(Path("/test.md"), "reindex")
        time.sleep(0.3)
        debouncer.stop()
        assert len(results) == 1
        assert results[0][1] == "reindex"

    def test_multiple_files(self):
        results = []

        def callback(path, action):
            results.append((path, action))

        debouncer = Debouncer(callback, delay=0.1)
        debouncer.start()
        debouncer.add_task(Path("/a.md"), "index")
        debouncer.add_task(Path("/b.md"), "index")
        time.sleep(0.3)
        debouncer.stop()
        assert len(results) == 2

    def test_stop_immediately(self):
        def callback(path, action):
            pass

        debouncer = Debouncer(callback, delay=10.0)
        debouncer.start()
        debouncer.stop()
        assert True
