"""
parser.py

Lightweight app-level TAT parser bridge.

V1 goal:
- read app .tat files
- return their raw text and basic metadata
- avoid full TAT runtime execution for now
"""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
TAT_APP_DIR = PROJECT_ROOT / "tat"

APP_TAT_FILES = [
    "world.tat",
    "char1.tat",
    "char2.tat",
    "relationship-char1-char2.tat",
    "actions.tat",
    "effects.tat",
]


def load_tat_sources():
    """
    Load all app-level TAT source files.
    """

    sources = {}

    for filename in APP_TAT_FILES:
        path = TAT_APP_DIR / filename
        sources[filename] = {
            "filename": filename,
            "path": str(path),
            "text": path.read_text(encoding="utf-8"),
        }

    return sources


def summarize_tat_sources():
    """
    Return simple metadata about app-level TAT files.
    Useful for debug output.
    """

    sources = load_tat_sources()

    return {
        filename: {
            "filename": source["filename"],
            "path": source["path"],
            "lineCount": len(source["text"].splitlines()),
            "characterCount": len(source["text"]),
        }
        for filename, source in sources.items()
    }