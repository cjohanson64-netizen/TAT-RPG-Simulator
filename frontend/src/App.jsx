import { useState } from "react";
import "./App.css";

import WorldPanel from "./components/WorldPanel";
import CharacterPanel from "./components/CharacterPanel";
import RelationshipPanel from "./components/RelationshipPanel";
import EventLog from "./components/EventLog";
import ControlsPanel from "./components/ControlsPanel";

import {
  getFallbackSimulationResult,
  getInitialSimulationResult,
  runSimulationTick,
} from "./api/simulationApi";

function wait(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

export default function App() {
  const [simulationResult, setSimulationResult] = useState(
    getFallbackSimulationResult
  );
  const [status, setStatus] = useState("ready");
  const [errorMessage, setErrorMessage] = useState("");

  async function handleReset() {
    try {
      setStatus("loading");
      setErrorMessage("");

      const result = await getInitialSimulationResult();

      setSimulationResult(result);
      setStatus("ready");
    } catch (error) {
      setStatus("error");
      setErrorMessage(error.message);
    }
  }

  async function handleRunTick() {
    if (!simulationResult || status === "running") return;

    try {
      setStatus("running");
      setErrorMessage("");

      const result = await runSimulationTick(simulationResult);

      setSimulationResult(result);
      setStatus("ready");
    } catch (error) {
      setStatus("error");
      setErrorMessage(error.message);
    }
  }

  async function handleRunTenTicks() {
    if (!simulationResult || status === "running") return;

    try {
      setStatus("running");
      setErrorMessage("");

      let currentResult = simulationResult;

      for (let i = 0; i < 10; i += 1) {
        const nextResult = await runSimulationTick(currentResult);

        setSimulationResult(nextResult);
        currentResult = nextResult;

        if (i < 9) {
          await wait(500);
        }
      }

      setStatus("ready");
    } catch (error) {
      setStatus("error");
      setErrorMessage(error.message);
    }
  }

  function handleDisplayNameChange(characterId, displayName) {
    setSimulationResult((currentResult) => {
      if (!currentResult) return currentResult;

      const nextResult = structuredClone(currentResult);

      nextResult.state.characters[characterId].displayName = displayName;
      nextResult.projection.characters[characterId].displayName = displayName;

      return nextResult;
    });
  }

  const projection = simulationResult.projection;

  return (
    <main className="app-shell">
      <WorldPanel world={projection.world} meta={projection.projectionMeta} />

      {errorMessage ? <p className="error-message">{errorMessage}</p> : null}

      <section className="middle-layout">
        <CharacterPanel
          character={projection.characters.char1}
          onDisplayNameChange={handleDisplayNameChange}
        />

        <section className="center-column">
          <RelationshipPanel
            relationship={projection.relationship}
            characters={projection.characters}
          />
          <EventLog events={projection.eventLog} />
        </section>

        <CharacterPanel
          character={projection.characters.char2}
          onDisplayNameChange={handleDisplayNameChange}
        />
      </section>

      <ControlsPanel
        onRunTick={handleRunTick}
        onRunTenTicks={handleRunTenTicks}
        onReset={handleReset}
        disabled={status === "running" || status === "loading"}
        status={status}
      />
    </main>
  );
}