# Experiments

| ID | Comparison | Metric | Script / config |
|---|---|---|---|
| E1 | Keyword+heuristic vs SetFit+LLM slot extraction | macro-F1, MAE, Spearman | `eval_judge.py` |
| E2 | Generic completeness vs task-aware completeness | MAE vs human, RQ1 | `eval_judge.py --mode generic` (TODO) |
| E3 | Rules-only vs rules+Presidio+safety model policy detection | P/R/F1, FPR per severity | TODO |
| E4 | Original vs optimized prompts | human-rated quality, task success | TODO |
| E5 | Token/cost before vs after optimization | cost per successful task | gateway logs |

Log every run to MLflow with: `rubric_version`, `templates_version`, `policy_version`,
judge model id, prompt version, dataset hash. Report quality and cost together.
