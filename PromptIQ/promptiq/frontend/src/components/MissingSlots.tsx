export default function MissingSlots({ items }: { items: string[] }) {
  if (!items.length) return null;
  return (
    <div className="card">
      <h3>Missing requirements</h3>
      {items.map((m) => (
        <span className="chip" key={m}>{m}</span>
      ))}
    </div>
  );
}
