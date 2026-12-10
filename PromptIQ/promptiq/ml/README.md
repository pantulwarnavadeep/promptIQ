# ML workspace

| Folder | Purpose |
|---|---|
| `data/raw` | Source prompts (synthetic or approved). Not committed. |
| `data/interim` | Annotation exports. |
| `data/processed` | Train/val/test splits (`split_dataset.py`). |
| `annotation/` | Guidelines + Label Studio config. |
| `src/` | Training, splitting, agreement, judge evaluation scripts. |
| `configs/` | Experiment configs. |
| `experiments/` | E1–E5 definitions and results. |
| `models/` | Trained artifacts (not committed). |
| `notebooks/` | Exploration (Colab-friendly). |

Pipeline:

```bash
pip install -r requirements.txt
python src/split_dataset.py data/interim/labels.jsonl data/processed
python src/agreement.py data/interim/double_annotated.jsonl
python src/train_intent_setfit.py --config configs/intent_setfit.yaml
python src/eval_judge.py data/processed/test.jsonl
```

**Rule:** the test split is human-labelled only. LLM-assisted pre-labels may be used for
train, never for test (avoids judge/label circularity).
