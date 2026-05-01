# TAT RPG Simulator

A tiny life-simulation prototype built with **Python**, **TryAngleTree (TAT)**, and **React**.

This project explores how semantic simulation systems can separate responsibilities across layers:

```txt
Python → simulation engine
TAT → semantic/source rule layer
React → UI rendering
````

The current V1 sim models two characters surviving together in a small world. Characters manage hunger, energy, food resources, relationship trust, frustration, gratitude, and memories. Over time, they make weighted decisions such as eating, gathering food, resting, asking for food, sharing, refusing, and apologizing.

---

## Current Features

* Two-character life simulation
* Hunger and energy tracking
* Food resource system
* Weighted action selection
* Social requests for food
* Sharing and refusal outcomes
* Relationship stats:

  * Trust
  * Familiarity
  * Gratitude
  * Frustration
* Recent relationship memories
* Conflict and repair loops
* Event log with categorized story entries
* React frontend with editable character names
* Flask API backend
* TAT files as semantic source artifacts

---

## Tech Stack

| Layer     | Tool         | Responsibility                                      |
| --------- | ------------ | --------------------------------------------------- |
| Backend   | Python       | Simulation state, action scoring, action resolution |
| Semantics | TAT          | Authored semantic/source graph files                |
| Frontend  | React + Vite | UI rendering and interaction                        |
| API       | Flask        | Connects frontend to simulation engine              |

---

## Project Structure

```txt
tat-rpg-simulator/
├── backend/
│   ├── api.py
│   ├── main.py
│   ├── simulation/
│   │   ├── actions.py
│   │   ├── needs.py
│   │   ├── projection.py
│   │   ├── resolver.py
│   │   └── tick.py
│   ├── snapshots/
│   └── tat_bridge/
│       ├── loader.py
│       ├── parser.py
│       └── writer.py
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── tat/
│   ├── actions.tat
│   ├── char1.tat
│   ├── char2.tat
│   ├── effects.tat
│   ├── relationship-char1-char2.tat
│   └── world.tat
└── README.md
```

---

## Getting Started

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd tat-rpg-simulator
```

---

## Backend Setup

From the project root:

```bash
python3 -m backend.api
```

The backend runs on:

```txt
http://localhost:5050
```

Useful API endpoints:

```txt
GET  /api/simulation/reset
POST /api/simulation/tick
```

---

## Frontend Setup

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend usually runs on:

```txt
http://localhost:5173
```

or another Vite-provided local URL.

---

## Running the Console Simulation

From the project root:

```bash
python3 -m backend.main
```

This prints the simulation state, projections, selected actions, and debug output to the terminal.

---

## Current Simulation Loop

The current V1 loop supports:

```txt
Need pressure
→ weighted action choice
→ action resolution
→ state update
→ projection
→ event log
```

Example events:

```txt
[Food] Day 1 - Morning: Carl ate some food.
[Social] Day 3 - Morning: Carl asked Jacob for food.
[Conflict] Day 14 - Morning: Jacob refused to share food with Carl.
[Repair] Day 15 - Evening: Carl apologized to Jacob.
[Gather] Day 18 - Morning: Carl gathered food.
[Rest] Day 20 - Night: Jacob rested and recovered energy.
```

---

## Design Philosophy

This project is a small experiment in semantic simulation architecture.

The goal is to keep each layer focused:

### Python

Python owns the simulation engine:

* State updates
* Need evaluation
* Action scoring
* Weighted decision making
* Action resolution
* API responses

### TAT

TAT acts as the semantic/source layer:

* World source files
* Character source files
* Relationship source files
* Action/effect source files

### React

React owns rendering:

* Character panels
* World panel
* Relationship panel
* Event log
* Controls
* API interaction

---

## Why This Project Matters

This project started as a tiny RPG/life-sim prototype, but it has become a practical test of a larger idea:

> Can simulation behavior be made more understandable by separating data, semantics, and rendering?

Instead of building all logic directly into the UI, this project keeps the frontend simple and lets the backend simulation produce clear projected state for React to display.

---

## V1 Status

Current V1 is functional.

Working systems:

* State loading
* Tick simulation
* Weighted action scoring
* Social interaction
* Conflict and repair
* Long-running simulation stability
* Frontend event log
* Editable character names
* API integration

---

## Future Ideas

Possible next steps:

* Character personalities
* Weather events
* Illness or injury
* More resources
* More relationship types
* Action score debug panel
* Event log filters
* Day grouping in the event log
* More TAT-driven rule parsing
* Save/load named simulations
* Multiple characters
* RPG-style traits, buffs, and debuffs

---

## Development Notes

Start backend:

```bash
python3 -m backend.api
```

Start frontend:

```bash
cd frontend
npm run dev
```

Run console simulation:

```bash
python3 -m backend.main
```

---

## License

MIT# TAT-RPG-Simulator
