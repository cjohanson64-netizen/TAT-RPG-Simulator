"""
api.py

Flask API for the V1 RPG Simulator backend.

This file exposes the simulation loop to the React frontend.

Endpoints:
- GET  /api/simulation/reset
- POST /api/simulation/tick
- POST /api/simulation/ticks
"""

from flask import Flask, jsonify, request
from flask_cors import CORS

from backend.tat_bridge.loader import load_initial_state
from backend.simulation.projection import project_state
from backend.simulation.tick import run_tick


app = Flask(__name__)
CORS(app)


@app.get("/api/health")
def health_check():
    return jsonify({"status": "ok"})


@app.get("/api/simulation/reset")
def reset_simulation():
    state = load_initial_state()

    return jsonify(
        {
            "state": state,
            "projection": project_state(state),
            "debug": {
                "needs": None,
                "selectedAction": {
                    "type": "reset",
                    "actor": None,
                    "target": None,
                    "resource": None,
                },
            },
        }
    )


@app.post("/api/simulation/tick")
def run_simulation_tick():
    payload = request.get_json(silent=True) or {}
    state = payload.get("state")

    if state is None:
        return jsonify({"error": "Missing required field: state"}), 400

    result = run_tick(state)

    return jsonify(result)


@app.post("/api/simulation/ticks")
def run_simulation_ticks():
    payload = request.get_json(silent=True) or {}
    state = payload.get("state")
    count = payload.get("count", 10)

    if state is None:
        return jsonify({"error": "Missing required field: state"}), 400

    if not isinstance(count, int) or count < 1:
        return jsonify({"error": "count must be a positive integer"}), 400

    result = None
    current_state = state

    for _ in range(count):
        result = run_tick(current_state)
        current_state = result["state"]

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5050)