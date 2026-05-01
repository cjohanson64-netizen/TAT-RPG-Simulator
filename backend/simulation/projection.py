"""
projection.py

Creates a frontend-friendly projection of the simulation state.

Projection should not mutate state.
Its job is to shape backend simulation data for display.
"""

from copy import deepcopy


def project_state(state):
    """
    Return a UI-ready snapshot of the current simulation state.
    """

    world = state["world"]
    characters = state["characters"]
    relationship = state["relationship"]
    event_log = state["eventLog"]
    time = world["time"]

    return {
        "projectionMeta": {
            "projectedTick": time["tick"],
            "projectedDay": time["day"],
            "projectedPhase": time["phase"],
            "description": "Visible simulation moment before next-tick cleanup.",
        },
        "world": {
            "location": world["location"],
            "day": time["day"],
            "phase": time["phase"],
            "tick": time["tick"],
            "resources": deepcopy(world["resources"]),
        },
        "characters": {
            "char1": _project_character(characters["char1"]),
            "char2": _project_character(characters["char2"]),
        },
        "relationship": {
            "id": relationship["id"],
            "char1ToChar2": deepcopy(relationship["char1ToChar2"]),
            "char2ToChar1": deepcopy(relationship["char2ToChar1"]),
            "recentMemories": deepcopy(relationship["recentMemories"]),
        },
        "eventLog": deepcopy(event_log),
    }


def _project_character(character):
    """
    Return a display-ready character snapshot.
    """

    return {
        "id": character["id"],
        "displayName": character["displayName"],
        "needs": deepcopy(character["needs"]),
        "mood": character["mood"],
        "currentAction": character["currentAction"],
    }