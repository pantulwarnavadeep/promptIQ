export type Decision = "allow" | "warn" | "review" | "block";

export interface Finding {
  rule_id: string;
  category: string;
  severity: "low" | "medium" | "high" | "critical";
  message: string;
}

export interface DimensionScore {
  dimension: string;
  score: number | null;
  evaluator: string;
  confidence: number | null;
  reason: string;
}

export interface FastEvaluation {
  interaction_id: string | null;
  policy: { decision: Decision; findings: Finding[]; policy_version: number };
  intent: { task: string; confidence: number; evaluator: string } | null;
  missing_requirements: string[];
  prompt_quality: {
    score: number | null;
    band: string | null;
    coverage: number;
    dimensions: DimensionScore[];
    rubric_version: number;
  } | null;
  redacted_prompt: string;
}
