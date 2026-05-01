export default function DebugPanel({ debug, characters }) {
  const needs = debug?.needs;
  const selectedAction = debug?.selectedAction;

  const char1Name = characters.char1.displayName;
  const char2Name = characters.char2.displayName;

  function getDisplayName(id) {
    if (!id) return "None";
    return characters[id]?.displayName ?? id;
  }

  return (
    <section className="debug-panel">
      <h2>Debug</h2>

      <h3>Needs</h3>

      {needs ? (
        <>
          <p>
            {char1Name}: Hunger {needs.char1.hunger}, Energy{" "}
            {needs.char1.energy}
          </p>
          <p>
            {char2Name}: Hunger {needs.char2.hunger}, Energy{" "}
            {needs.char2.energy}
          </p>
        </>
      ) : (
        <p>No need evaluation yet.</p>
      )}

      <h3>Selected Action</h3>

      {selectedAction ? (
        <>
          <p>Type: {selectedAction.type}</p>
          <p>Actor: {getDisplayName(selectedAction.actor)}</p>
          <p>Target: {getDisplayName(selectedAction.target)}</p>
        </>
      ) : (
        <p>No selected action yet.</p>
      )}
    </section>
  );
}