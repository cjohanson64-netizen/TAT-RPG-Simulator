"""
needs.py

Evaluates character needs and converts numeric values into semantic labels.

For V1:
- hunger increases urgency as the number gets higher
- energy decreases urgency as the number gets lower
"""


def evaluate_needs(state):
    """
    Return semantic need evaluations for each character.
    """

    characters = state["characters"]

    return {
        character_id: {
            "hunger": classify_hunger(character["needs"]["hunger"]),
            "energy": classify_energy(character["needs"]["energy"]),
        }
        for character_id, character in characters.items()
    }


def classify_hunger(value):
    """
    Higher hunger means greater urgency.
    """

    if value >= 75:
        return "high"
    if value >= 45:
        return "medium"
    return "low"


def classify_energy(value):
    """
    Lower energy means greater tiredness.
    """

    if value <= 25:
        return "low"
    if value <= 55:
        return "medium"
    return "high"