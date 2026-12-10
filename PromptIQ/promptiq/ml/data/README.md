# Dataset schema (JSONL, one record per line)

```json
{
  "prompt_id": "P001",
  "template_id": "T-email-03",
  "prompt": "Analyze this sales dataset",
  "task_category": "data_analysis",
  "requirement_completeness": 35,
  "context_sufficiency": 40,
  "clarity": 80,
  "task_definition": 60,
  "output_constraints": 20,
  "human_quality_label": "poor",
  "missing_requirements": ["objective", "dimensions", "output_format"],
  "policy_category": null,
  "policy_severity": null,
  "response": null,
  "annotator_id": "A1",
  "label_source": "human"
}
```

`template_id` groups near-duplicate prompts so splits never leak a template across train/test.
`label_source` is `human` or `llm_prelabel`; test split must be `human` only.
