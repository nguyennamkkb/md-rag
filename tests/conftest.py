from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / "fixtures" / "sample_docs"
MOOD_TRACKER_DIR = FIXTURES_DIR / "mood-tracker-mini"


def read_fixture(name: str) -> str:
    path = FIXTURES_DIR / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    raise FileNotFoundError(f"Fixture not found: {name}")


def read_mood_tracker(name: str) -> str:
    path = MOOD_TRACKER_DIR / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    raise FileNotFoundError(f"MoodTracker fixture not found: {name}")
