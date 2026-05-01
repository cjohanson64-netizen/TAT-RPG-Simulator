export default function WorldPanel({ world, meta }) {
  return (
    <section className="world-panel">
      <h2>World</h2>

      <p>
        {world.location} · Day {world.day} · {world.phase}
      </p>

      <p>Food: {world.resources.food}</p>

      <p className="meta-text">
        Tick {meta.projectedTick} · {meta.description}
      </p>
    </section>
  );
}