"""
actions.py

Scores possible actions and chooses the highest-scoring action.

This replaces strict priority branching with deterministic action scoring.

Current supported actions:
- wait
- rest
- eat_food
- gather_food
- ask_for_food
- apologize

V1 scoring goal:
- keep behavior explainable
- reduce brittle priority chains
- prepare for weighted/random selection later
- prevent social request spam through recent-action pressure
"""

import random

def choose_action(state, need_evaluations):
    """
    Choose one action for the current simulation tick.

    V1 turn rule:
    - Char1 acts on even ticks.
    - Char2 acts on odd ticks.
    """

    tick = state["world"]["time"]["tick"]

    if tick % 2 == 0:
        return choose_action_for_character(
            state=state,
            need_evaluations=need_evaluations,
            actor_id="char1",
            target_id="char2",
        )

    return choose_action_for_character(
        state=state,
        need_evaluations=need_evaluations,
        actor_id="char2",
        target_id="char1",
    )


def choose_action_for_character(state, need_evaluations, actor_id, target_id):
    """
    Score all available actions for one character and return one action.

    Weighted choice means:
    - higher scores are more likely to be selected
    - lower scores can still occasionally happen
    - zero-score actions are excluded
    """

    scored_actions = score_actions_for_character(
        state=state,
        need_evaluations=need_evaluations,
        actor_id=actor_id,
        target_id=target_id,
    )

    selected_scored_action = choose_weighted_action(scored_actions, actor_id)

    return selected_scored_action["action"]


def choose_weighted_action(scored_actions, actor_id):
    """
    Choose one action using score as probability weight.

    If every score is 0 or lower, fall back to wait for this actor.
    """

    viable_actions = [
        scored_action
        for scored_action in scored_actions
        if scored_action["score"] > 0
    ]

    if not viable_actions:
        return {
            "action": make_action("wait", actor_id),
            "score": 1,
            "reason": "Fallback wait because no viable actions were available.",
        }

    weights = [scored_action["score"] for scored_action in viable_actions]

    return random.choices(
        viable_actions,
        weights=weights,
        k=1,
    )[0]
    
def score_actions_for_character(state, need_evaluations, actor_id, target_id):
    """
    Return scored action candidates for one character.

    This function is intentionally explicit and readable.
    Later, this can become TAT-driven, personality-driven, weather-driven,
    illness-driven, or random-weighted.
    """

    actor_needs = need_evaluations[actor_id]
    target_needs = need_evaluations[target_id]
    recent_food_requests = count_recent_food_requests(state)

    target = state["characters"][target_id]

    relationship_toward_target = get_relationship_toward(
        state,
        actor_id=actor_id,
        target_id=target_id,
    )

    food_available = state["world"]["resources"]["food"] > 0
    recent_actor_requests = count_recent_actor_requests(state, actor_id)

    candidates = [
        {
            "action": make_action("wait", actor_id),
            "score": score_wait(),
            "reason": "Default fallback action.",
        },
        {
            "action": make_action("rest", actor_id),
            "score": score_rest(actor_needs),
            "reason": "Recover energy when tired.",
        },
        {
            "action": make_action("gather_food", actor_id, resource="food"),
            "score": score_gather_food(actor_needs, food_available),
            "reason": "Recover food when resources are low.",
        },
        {
            "action": make_action("eat_food", actor_id, resource="food"),
            "score": score_eat_food(actor_needs, food_available),
            "reason": "Use available food to reduce hunger.",
        },
        {
            "action": make_action(
                "ask_for_food",
                actor_id,
                target_id=target_id,
                resource="food",
            ),
            "score": score_ask_for_food(
                actor_needs=actor_needs,
                target_needs=target_needs,
                relationship_toward_target=relationship_toward_target,
                food_available=food_available,
                recent_actor_requests=recent_actor_requests,
                recent_food_requests=recent_food_requests,
            ),
            "reason": f"Ask {target['displayName']} for help.",
        },
        {
            "action": make_action("apologize", actor_id, target_id=target_id),
            "score": score_apologize(relationship_toward_target),
            "reason": f"Repair relationship with {target['displayName']}.",
        },
    ]

    return candidates


def make_action(action_type, actor_id, target_id=None, resource=None):
    """
    Create an action payload with the same shape expected by resolver.py.
    """

    return {
        "type": action_type,
        "actor": actor_id,
        "target": target_id,
        "resource": resource,
    }


def score_wait():
    """
    Waiting should almost never win unless no other action matters.
    """

    return 1


def score_rest(actor_needs):
    """
    Rest becomes more attractive as energy decreases.

    Medium energy should not trigger constant topping-off.
    """

    energy = actor_needs["energy"]

    if energy == "low":
        return 90

    if energy == "medium":
        return 18

    return 0


def score_gather_food(actor_needs, food_available):
    """
    Gathering is useful when food is unavailable and the actor has enough energy.
    """

    if food_available:
        return 0

    if actor_needs["energy"] == "low":
        return 5

    if actor_needs["hunger"] == "high":
        return 82

    if actor_needs["hunger"] == "medium":
        return 58

    return 20


def score_eat_food(actor_needs, food_available):
    """
    Eating is useful when hungry and food exists.

    Medium hunger should be tolerated somewhat so social behavior and
    other actions can still compete.
    """

    if not food_available:
        return 0

    if actor_needs["hunger"] == "high":
        return 68

    if actor_needs["hunger"] == "medium":
        return 12

    return 0


def score_ask_for_food(
    actor_needs,
    target_needs,
    relationship_toward_target,
    food_available,
    recent_actor_requests,
    recent_food_requests,
):
    """
    Asking for food is useful when hungry, but socially constrained.

    The score increases with:
    - actor hunger
    - trust
    - familiarity

    The score decreases with:
    - actor frustration
    - target low energy
    - target high hunger
    - no available food
    - recent repeated asking
    """

    if not food_available:
        return 0

    if actor_needs["hunger"] == "high":
        score = 60
    elif actor_needs["hunger"] == "medium":
        score = 28
    else:
        return 0

    trust = relationship_toward_target["trust"]
    familiarity = relationship_toward_target["familiarity"]
    frustration = relationship_toward_target["frustration"]

    if trust >= 75:
        score += 18
    elif trust >= 60:
        score += 12
    elif trust >= 45:
        score += 8
    else:
        score -= 20

    if familiarity >= 30:
        score += 10
    elif familiarity >= 20:
        score += 5

    if frustration >= 20:
        score -= 35
    elif frustration >= 10:
        score -= 15

    if target_needs["energy"] == "low":
        score -= 35
    elif target_needs["energy"] == "medium":
        score -= 4

    if target_needs["hunger"] == "high":
        score -= 30
    elif target_needs["hunger"] == "medium":
        score -= 4

    score -= recent_actor_requests * 25
    score -= recent_food_requests * 12

    return max(0, score)


def score_apologize(relationship_toward_target):
    """
    Apology becomes attractive once frustration is meaningfully high.
    """

    frustration = relationship_toward_target["frustration"]

    if frustration >= 35:
        return 95

    if frustration >= 20:
        return 75

    if frustration >= 10:
        return 25

    return 0


def count_recent_actor_requests(state, actor_id):
    """
    Count how often this actor recently asked for food.

    This creates a soft social cooldown without adding explicit cooldown state.
    It prevents ask/share loops from becoming too spammy.
    """

    recent_events = state["eventLog"][-6:]

    return sum(
        1
        for event in recent_events
        if event.get("actor") == actor_id
        and "asked" in event.get("text", "")
        and "for food" in event.get("text", "")
    )
    
def count_recent_food_requests(state):
    recent_events = state["eventLog"][-8:]

    return sum(
        1
        for event in recent_events
        if "asked" in event.get("text", "")
        and "for food" in event.get("text", "")
    )


def get_relationship_toward(state, actor_id, target_id):
    """
    Return the relationship metrics from actor toward target.

    Internal ids remain char1/char2 even when display names change.
    """

    relationship = state["relationship"]

    if actor_id == "char1" and target_id == "char2":
        return relationship["char1ToChar2"]

    if actor_id == "char2" and target_id == "char1":
        return relationship["char2ToChar1"]

    raise ValueError(f"Unsupported relationship direction: {actor_id} -> {target_id}")