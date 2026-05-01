export default function RelationshipPanel({ relationship, characters }) {
  const char1Name = characters.char1.displayName;
  const char2Name = characters.char2.displayName;

  return (
    <section className="relationship-panel">
      <h2>Relationship</h2>

      <p>
        {char1Name} → {char2Name} Trust: {relationship.char1ToChar2.trust}
      </p>
      <p>
        {char1Name} → {char2Name} Gratitude:{" "}
        {relationship.char1ToChar2.gratitude}
      </p>
      <p>
        {char2Name} → {char1Name} Trust: {relationship.char2ToChar1.trust}
      </p>

      <h3>Recent Memories</h3>

      {relationship.recentMemories.length === 0 ? (
        <p>No memories yet.</p>
      ) : (
        relationship.recentMemories.map((memory, index) => (
          <p key={`${memory}-${index}`}>{memory}</p>
        ))
      )}
    </section>
  );
}
