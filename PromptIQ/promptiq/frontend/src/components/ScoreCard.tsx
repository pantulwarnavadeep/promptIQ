import type { FastEvaluation } from "../types/evaluation";

export default function ScoreCard({ pq }: { pq: NonNullable<FastEvaluation["prompt_quality"]> }) {
  return (
    <div className="card">
      <h3>
        Prompt quality: {pq.score ?? "–"} {pq.band && <small>({pq.band})</small>}
      </h3>
      <small>Coverage {(pq.coverage * 100).toFixed(0)}% of rubric · rubric v{pq.rubric_version}</small>
      <ul>
        {pq.dimensions.map((d) => (
          <li key={d.dimension}>
            <strong>{d.dimension}</strong>: {d.score ?? "n/a"} — {d.reason}{" "}
            <small>({d.evaluator})</small>
          </li>
        ))}
      </ul>
    </div>
  );
}
