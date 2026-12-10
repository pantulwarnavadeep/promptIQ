import type { FastEvaluation } from "../types/evaluation";

export default function PolicyBanner({ policy }: { policy: FastEvaluation["policy"] }) {
  if (policy.decision === "allow") return null;
  return (
    <div className={`banner ${policy.decision}`}>
      <strong>Policy: {policy.decision}</strong>
      <ul>
        {policy.findings.map((f, i) => (
          <li key={i}>[{f.severity}] {f.message} ({f.rule_id})</li>
        ))}
      </ul>
    </div>
  );
}
