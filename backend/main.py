"""
main.py

Simple command-line entry point for the V1 backend simulation.
"""

from pprint import pprint

from backend.tat_bridge.loader import load_initial_state
from backend.tat_bridge.writer import write_snapshot
from backend.tat_bridge.parser import summarize_tat_sources
from backend.simulation.tick import run_tick


def main():
    state = load_initial_state()

    print("\n=== TAT Sources ===")
    pprint(summarize_tat_sources())

    print("\n=== Initial State ===")
    pprint(state)

    for tick_number in range(1, 21):
        print(f"\n=== Running Tick {tick_number} ===")

        result = run_tick(state)
        state = result["state"]

        print("\n=== Projection ===")
        pprint(result["projection"])

        print("\n=== Debug ===")
        pprint(result["debug"])

    snapshot_path = write_snapshot(state)

    print("\n=== Snapshot Written ===")
    print(snapshot_path)


if __name__ == "__main__":
    main()