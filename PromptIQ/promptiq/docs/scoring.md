# Scoring

`S = Σ wᵢ·sᵢ / Σ wᵢ` over **scored** dimensions only. `coverage = Σ wᵢ (scored)`.
A fast-path score has partial coverage until the judge adds the remaining dimensions;
the UI must show coverage.

Weights live in `config/rubrics/rubric_v1.yaml` and are hypotheses until calibrated
against human labels (fit weights to `human_quality_label`, report on held-out test).
