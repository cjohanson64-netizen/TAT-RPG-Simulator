"""
tick.py

Runs one simulation tick.

The tick pipeline is intentionally explicit:

1. Evaluate needs
2. Choose action
3. Resolve action
4. Project visible result of the action
5. Clear transient action state
6. Decay semi-persistent mood state
7. Apply passive state changes
8. Advance time
"""

from backend.simulation.needs import evaluate_needs
from backend.simulation.actions import choose_action
from backend.simulation.resolver import resolve_action
from backend.simulation.projection import project_state


TIME_PHASES = ["morning", "afternoon", "evening", "night"]

MOOD_DECAY = {
    "grateful": "neutral",
    "helpful": "neutral",
    "frustrated": "neutral",
    "reserved": "neutral",
    "satisfied": "neutral",
    "rested": "neutral",
    "apologetic": "neutral",
    "receptive": "neutral",
    "productive": "neutral",
}


def run_tick(state):
    """
    Run one full simulation tick and return:
    - updated raw state for the next tick
    - frontend-ready projection for the completed tick
    """

    need_evaluations = evaluate_needs(state)
    action = choose_action(state, need_evaluations)
    next_state = resolve_action(state, action)

    visible_projection = project_state(next_state)

    _clear_current_actions(next_state)
    _decay_moods(next_state)
    _apply_passive_state_changes(next_state)
    _advance_time(next_state)

    return {
        "state": next_state,
        "projection": visible_projection,
        "debug": {
            "needs": need_evaluations,
            "selectedAction": action,
        },
    }


def _clear_current_actions(state):
    """
    Clear transient character actions after they have been projected.

    currentAction describes what happened during the visible tick.
    It should not persist as lasting state.
    """

    for character in state["characters"].values():
        character["currentAction"] = None


def _decay_moods(state):
    """
    Decay semi-persistent moods after they have been projected.

    For V1, emotional reactions last for the visible tick and then settle.
    Later, this can become multi-tick emotional decay.
    """

    for character in state["characters"].values():
        current_mood = character["mood"]
        character["mood"] = MOOD_DECAY.get(current_mood, current_mood)


def _apply_passive_state_changes(state):
    """
    Apply background world pressure each tick.

    For V1:
    - hunger slowly increases
    - energy slowly decreases

    These changes make the simulation keep moving even when no major action occurs.
    """

    for character in state["characters"].values():
        character["needs"]["hunger"] = min(
            100,
            character["needs"]["hunger"] + 5,
        )

        character["needs"]["energy"] = max(
            0,
            character["needs"]["energy"] - 3,
        )


def _advance_time(state):
    """
    Advance world time by one tick.

    Every tick moves to the next phase.
    After night, the day increments and phase resets to morning.
    """

    time = state["world"]["time"]

    time["tick"] += 1

    current_phase = time["phase"]
    current_index = TIME_PHASES.index(current_phase)
    next_index = (current_index + 1) % len(TIME_PHASES)

    time["phase"] = TIME_PHASES[next_index]

    if time["phase"] == "morning":
        time["day"] += 1