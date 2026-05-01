"""
loader.py

Loads the initial V1 simulation state.

For now, this returns a plain Python dictionary that acts as the
projected runtime state for the simulator.

The app-level TAT files live in /tat.
The TAT language/runtime lives in /tat/tat-lib.
"""

from copy import deepcopy


INITIAL_STATE = {
    "world": {
        "location": "Cabin",
        "time": {
            "day": 1,
            "phase": "morning",
            "tick": 0,
        },
        "resources": {
            "food": 3,
        },
    },
    "characters": {
        "char1": {
            "id": "char1",
            "displayName": "Char1",
            "needs": {
                "hunger": 80,
                "energy": 60,
            },
            "mood": "neutral",
            "currentAction": None,
        },
        "char2": {
            "id": "char2",
            "displayName": "Char2",
            "needs": {
                "hunger": 35,
                "energy": 70,
            },
            "mood": "neutral",
            "currentAction": None,
        },
    },
    "relationship": {
        "id": "relationship-char1-char2",
        "char1ToChar2": {
            "trust": 50,
            "familiarity": 20,
            "gratitude": 0,
            "frustration": 0,
        },
        "char2ToChar1": {
            "trust": 50,
            "familiarity": 20,
            "gratitude": 0,
            "frustration": 0,
        },
        "recentMemories": [],
    },
    "eventLog": [],
}


def load_initial_state():
    """
    Return a fresh copy of the initial simulation state.

    deepcopy prevents accidental mutation of INITIAL_STATE across runs.
    """
    return deepcopy(INITIAL_STATE)