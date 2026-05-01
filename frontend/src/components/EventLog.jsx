const PHASES = ["morning", "afternoon", "evening", "night"];

export default function EventLog({ events }) {
  return (
    <section className="event-log-panel">
      <h2>Event Log</h2>

      {events.length === 0 ? (
        <p>No events yet.</p>
      ) : (
        events.map((event, index) => {
          const category = formatCategory(event.category);

          return (
            <p className="event-log-item" key={`${event.tick}-${index}`}>
              <span className={`event-category-pill ${getCategoryClass(event.category)}`}>
                {category}
              </span>{" "}
              <strong>{formatEventTime(event)}:</strong> {event.text}
            </p>
          );
        })
      )}
    </section>
  );
}

function formatEventTime(event) {
  const day = event.day ?? Math.floor(event.tick / PHASES.length) + 1;
  const phase = event.phase ?? PHASES[event.tick % PHASES.length];

  return `Day ${day} - ${capitalize(phase)}`;
}

function formatCategory(category) {
  if (!category) return "General";

  return category
    .split("_")
    .map(capitalize)
    .join(" ");
}

function getCategoryClass(category) {
  const normalizedCategory = category ?? "general";

  return `event-category-${normalizedCategory}`;
}

function capitalize(value) {
  if (!value) return "";

  return value.charAt(0).toUpperCase() + value.slice(1);
}