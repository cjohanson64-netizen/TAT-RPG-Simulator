"""
writer.py

Writes simulation snapshots without mutating canonical TAT files.

V1 rule:
- app .tat files are semantic definitions
- runtime simulation state remains Python data
- snapshots can be written separately for debugging
"""

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_DIR = PROJECT_ROOT / "backend" / "snapshots"


def write_snapshot(state, filename="latest-state.json"):
    """
    Write the current simulation state to backend/snapshots.
    """

    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    path = SNAPSHOT_DIR / filename

    path.write_text(
        json.dumps(state, indent=2),
        encoding="utf-8",
    )

    return str(path)