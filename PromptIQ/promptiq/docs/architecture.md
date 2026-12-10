# Architecture

## Pipeline

1. **Policy gate (sync)** — YAML rules (regex/keyword), Presidio PII, optional safety model.
   Deterministic severity → `allow | warn | review | block`. Redaction happens here.
2. **Task-aware analysis (sync)** — intent (keyword baseline → SetFit), slot extraction
   against `config/task_templates`, completeness + output-constraint scores.
3. **LLM judge (async, arq)** — redacted text only; rubric prompt; Pydantic-validated JSON.
4. **Recommend + rescore (async)** — rewrite with placeholders, rescore with a different model.
5. **Persistence** — redacted text, versioned per-dimension scores with evidence.

## Module boundaries

`engines/*` are pure and testable (no DB, no HTTP). `pipeline/` wires them.
`api/` and `workers/` are thin adapters. Swap any engine without touching the others.

## Three scores, never merged with policy

| Score | Source |
|---|---|
| Prompt Quality | rubric dims (completeness, context, clarity, task definition, constraints) |
| Response Quality | judge response dims (when response provided) |
| Interaction Efficiency | provider-reported usage, iterations, cost per successful task |
