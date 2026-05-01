const API_BASE_URL = "http://localhost:5050/api";

export function getFallbackSimulationResult() {
  return {
    state: {
      world: {
        location: "Cabin",
        time: {
          day: 1,
          phase: "morning",
          tick: 0,
        },
        resources: {
          food: 3,
        },
      },
      characters: {
        char1: {
          id: "char1",
          displayName: "Char1",
          needs: {
            hunger: 80,
            energy: 60,
          },
          mood: "neutral",
          currentAction: null,
        },
        char2: {
          id: "char2",
          displayName: "Char2",
          needs: {
            hunger: 35,
            energy: 70,
          },
          mood: "neutral",
          currentAction: null,
        },
      },
      relationship: {
        id: "relationship-char1-char2",
        char1ToChar2: {
          trust: 50,
          familiarity: 20,
          gratitude: 0,
          frustration: 0,
        },
        char2ToChar1: {
          trust: 50,
          familiarity: 20,
          gratitude: 0,
          frustration: 0,
        },
        recentMemories: [],
      },
      eventLog: [],
    },
    projection: {
      projectionMeta: {
        projectedTick: 0,
        projectedDay: 1,
        projectedPhase: "morning",
        description: "Local fallback state. Click Reset to load backend state.",
      },
      world: {
        location: "Cabin",
        day: 1,
        phase: "morning",
        tick: 0,
        resources: {
          food: 3,
        },
      },
      characters: {
        char1: {
          id: "char1",
          displayName: "Char1",
          needs: {
            hunger: 80,
            energy: 60,
          },
          mood: "neutral",
          currentAction: null,
        },
        char2: {
          id: "char2",
          displayName: "Char2",
          needs: {
            hunger: 35,
            energy: 70,
          },
          mood: "neutral",
          currentAction: null,
        },
      },
      relationship: {
        id: "relationship-char1-char2",
        char1ToChar2: {
          trust: 50,
          familiarity: 20,
          gratitude: 0,
          frustration: 0,
        },
        char2ToChar1: {
          trust: 50,
          familiarity: 20,
          gratitude: 0,
          frustration: 0,
        },
        recentMemories: [],
      },
      eventLog: [],
    },
    debug: {
      needs: null,
      selectedAction: {
        type: "local_fallback",
        actor: null,
        target: null,
        resource: null,
      },
    },
  };
}

export async function getInitialSimulationResult() {
  const response = await fetch(`${API_BASE_URL}/simulation/reset`);

  if (!response.ok) {
    throw new Error("Failed to reset simulation.");
  }

  return response.json();
}

export async function runSimulationTick(simulationResult) {
  const response = await fetch(`${API_BASE_URL}/simulation/tick`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      state: simulationResult.state,
    }),
  });

  if (!response.ok) {
    throw new Error("Failed to run simulation tick.");
  }

  return response.json();
}

export async function runSimulationTicks(simulationResult, count = 10) {
  const response = await fetch(`${API_BASE_URL}/simulation/ticks`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      state: simulationResult.state,
      count,
    }),
  });

  if (!response.ok) {
    throw new Error("Failed to run simulation ticks.");
  }

  return response.json();
}