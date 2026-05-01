function formatStateLabel(value) {
  if (!value) return "None";

  return value.charAt(0).toUpperCase() + value.slice(1);
}

export default function CharacterPanel({ character, onDisplayNameChange }) {
  return (
    <section className="character-panel">
      <label className="character-name-label" htmlFor={`${character.id}-name`}>
        Display Name
      </label>

      <input
        id={`${character.id}-name`}
        className="character-name-input"
        value={character.displayName}
        onChange={(event) =>
          onDisplayNameChange(character.id, event.target.value)
        }
      />

      <p>Hunger: {character.needs.hunger}</p>
      <p>Energy: {character.needs.energy}</p>
      <p>Mood: {formatStateLabel(character.mood)}</p>
      <p>Action: {formatStateLabel(character.currentAction)}</p>
    </section>
  );
}
