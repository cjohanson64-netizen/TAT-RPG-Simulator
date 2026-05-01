"""
resolver.py

Applies action effects to the simulation state.

Current supported actions:
- ask_for_food
- eat_food
- gather_food
- rest
- apologize
- wait

The resolver is where selected actions become world changes,
relationship changes, memories, and event log entries.
"""

from copy import deepcopy


def resolve_action(state, action):
    """
    Resolve one selected action and return the updated state.

    This function does not mutate the original state.
    """

    next_state = deepcopy(state)

    if action["type"] == "ask_for_food":
        return _resolve_ask_for_food(next_state, action)

    if action["type"] == "eat_food":
        return _resolve_eat_food(next_state, action)

    if action["type"] == "gather_food":
        return _resolve_gather_food(next_state, action)

    if action["type"] == "rest":
        return _resolve_rest(next_state, action)

    if action["type"] == "apologize":
        return _resolve_apologize(next_state, action)

    if action["type"] == "wait":
        return _resolve_wait(next_state, action)

    _append_event(
        next_state,
        f"Unknown action: {action['type']}",
        actor=action.get("actor"),
        target=action.get("target"),
        category="system",
    )
    return next_state


def _resolve_ask_for_food(state, action):
    actor_id = action["actor"]
    target_id = action["target"]

    actor = state["characters"][actor_id]
    target = state["characters"][target_id]

    target_relationship = _get_relationship_toward(
        state,
        actor_id=target_id,
        target_id=actor_id,
    )

    target_trust = target_relationship["trust"]
    target_energy = target["needs"]["energy"]
    food_available = state["world"]["resources"]["food"] > 0
    target_hunger = target["needs"]["hunger"]

    actor["currentAction"] = "asking for food"
    target["currentAction"] = "considering request"

    _append_event(
        state,
        f"{actor['displayName']} asked {target['displayName']} for food.",
        actor=actor_id,
        target=target_id,
        category="social",
    )

    should_share = (
        food_available
        and target_trust >= 40
        and target_energy >= 35
        and target_hunger < 60
    )

    if should_share:
        return _share_food(state, actor_id, target_id)

    return _refuse_food(state, actor_id, target_id)


def _resolve_eat_food(state, action):
    actor_id = action["actor"]
    actor = state["characters"][actor_id]

    food_available = state["world"]["resources"]["food"] > 0

    if not food_available:
        actor["currentAction"] = "looked for food"
        actor["mood"] = "frustrated"

        _append_event(
            state,
            f"{actor['displayName']} looked for food, but none was available.",
            actor=actor_id,
            target=None,
            category="food",
        )

        return state

    state["world"]["resources"]["food"] = max(
        0,
        state["world"]["resources"]["food"] - 1,
    )

    actor["needs"]["hunger"] = max(0, actor["needs"]["hunger"] - 40)
    actor["needs"]["energy"] = min(100, actor["needs"]["energy"] + 5)

    actor["mood"] = "satisfied"
    actor["currentAction"] = "ate food"

    _append_event(
        state,
        f"{actor['displayName']} ate some food.",
        actor=actor_id,
        target=None,
        category="food",
    )

    return state


def _resolve_gather_food(state, action):
    actor_id = action["actor"]
    actor = state["characters"][actor_id]

    state["world"]["resources"]["food"] = min(
        10,
        state["world"]["resources"]["food"] + 2,
    )

    actor["needs"]["energy"] = max(0, actor["needs"]["energy"] - 12)
    actor["needs"]["hunger"] = min(100, actor["needs"]["hunger"] + 5)

    actor["mood"] = "productive"
    actor["currentAction"] = "gathering food"

    _append_event(
        state,
        f"{actor['displayName']} gathered food.",
        actor=actor_id,
        target=None,
        category="gather",
    )

    return state


def _resolve_rest(state, action):
    actor_id = action["actor"]
    actor = state["characters"][actor_id]

    actor["needs"]["energy"] = min(100, actor["needs"]["energy"] + 30)
    actor["needs"]["hunger"] = min(100, actor["needs"]["hunger"] + 8)

    actor["mood"] = "rested"
    actor["currentAction"] = "resting"

    _append_event(
        state,
        f"{actor['displayName']} rested and recovered energy.",
        actor=actor_id,
        target=None,
        category="rest",
    )

    return state


def _resolve_apologize(state, action):
    actor_id = action["actor"]
    target_id = action["target"]

    actor = state["characters"][actor_id]
    target = state["characters"][target_id]

    relationship_toward_target = _get_relationship_toward(
        state,
        actor_id=actor_id,
        target_id=target_id,
    )

    relationship_toward_target["frustration"] = max(
        0,
        relationship_toward_target["frustration"] - 20,
    )
    relationship_toward_target["trust"] = min(
        100,
        relationship_toward_target["trust"] + 4,
    )
    relationship_toward_target["familiarity"] = min(
        100,
        relationship_toward_target["familiarity"] + 3,
    )

    actor["mood"] = "apologetic"
    target["mood"] = "receptive"

    actor["currentAction"] = "apologized"
    target["currentAction"] = "heard apology"

    memory = f"{actor['displayName']} apologized to {target['displayName']}."
    _append_memory(state, memory)

    _append_event(
        state,
        memory,
        actor=actor_id,
        target=target_id,
        category="repair",
    )

    return state


def _share_food(state, actor_id, target_id):
    actor = state["characters"][actor_id]
    target = state["characters"][target_id]

    actor_relationship = _get_relationship_toward(
        state,
        actor_id=actor_id,
        target_id=target_id,
    )
    target_relationship = _get_relationship_toward(
        state,
        actor_id=target_id,
        target_id=actor_id,
    )

    state["world"]["resources"]["food"] = max(
        0,
        state["world"]["resources"]["food"] - 1,
    )

    actor["needs"]["hunger"] = max(0, actor["needs"]["hunger"] - 35)
    target["needs"]["energy"] = max(0, target["needs"]["energy"] - 10)

    actor_relationship["trust"] = min(
        100,
        actor_relationship["trust"] + 8,
    )
    actor_relationship["gratitude"] = min(
        100,
        actor_relationship["gratitude"] + 12,
    )
    target_relationship["familiarity"] = min(
        100,
        target_relationship["familiarity"] + 5,
    )

    actor["mood"] = "grateful"
    target["mood"] = "helpful"

    actor["currentAction"] = "received food"
    target["currentAction"] = "shared food"

    memory = f"{target['displayName']} shared food with {actor['displayName']}."
    _append_memory(state, memory)

    _append_event(
        state,
        memory,
        actor=target_id,
        target=actor_id,
        category="social",
    )

    return state


def _refuse_food(state, actor_id, target_id):
    actor = state["characters"][actor_id]
    target = state["characters"][target_id]

    actor_relationship = _get_relationship_toward(
        state,
        actor_id=actor_id,
        target_id=target_id,
    )

    actor_relationship["trust"] = max(
        0,
        actor_relationship["trust"] - 5,
    )
    actor_relationship["frustration"] = min(
        100,
        actor_relationship["frustration"] + 12,
    )

    actor["mood"] = "frustrated"
    target["mood"] = "reserved"

    actor["currentAction"] = "request refused"
    target["currentAction"] = "refused request"

    memory = f"{target['displayName']} refused to share food with {actor['displayName']}."
    _append_memory(state, memory)

    _append_event(
        state,
        memory,
        actor=target_id,
        target=actor_id,
        category="conflict",
    )

    return state


def _resolve_wait(state, action):
    actor_id = action["actor"]
    actor = state["characters"][actor_id]

    actor["currentAction"] = "waiting"

    return state


def _get_relationship_toward(state, actor_id, target_id):
    """
    Return relationship metrics from actor toward target.
    """

    relationship = state["relationship"]

    if actor_id == "char1" and target_id == "char2":
        return relationship["char1ToChar2"]

    if actor_id == "char2" and target_id == "char1":
        return relationship["char2ToChar1"]

    raise ValueError(f"Unsupported relationship direction: {actor_id} -> {target_id}")


def _append_event(state, text, actor=None, target=None, category="general"):
    time = state["world"]["time"]

    state["eventLog"].append(
        {
            "tick": time["tick"],
            "day": time["day"],
            "phase": time["phase"],
            "category": category,
            "text": text,
            "actor": actor,
            "target": target,
        }
    )


def _append_memory(state, text):
    state["relationship"]["recentMemories"].append(text)

    state["relationship"]["recentMemories"] = state["relationship"]["recentMemories"][-5:]