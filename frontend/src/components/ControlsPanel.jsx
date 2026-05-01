export default function ControlsPanel({
  onRunTick,
  onRunTenTicks,
  onReset,
  disabled = false,
  status = "ready",
}) {
  const isRunning = status === "running";

  return (
    <section className="controls-panel">
      <button onClick={onRunTick} disabled={disabled}>
        {isRunning ? "Running..." : "Run Tick"}
      </button>

      <button onClick={onRunTenTicks} disabled={disabled}>
        {isRunning ? "Running..." : "Run 10 Ticks"}
      </button>

      <button onClick={onReset} disabled={disabled}>
        Reset
      </button>
    </section>
  );
}