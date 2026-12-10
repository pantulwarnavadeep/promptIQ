"""Compare fast-path / judge scores against human labels: MAE + Spearman.
Run from repo root with backend on PYTHONPATH:  PYTHONPATH=backend python ml/src/eval_judge.py ...
"""
import json
import sys
from pathlib import Path

from scipy.stats import spearmanr

from app.pipeline.orchestrator import Orchestrator
from app.schemas.evaluation import EvaluateRequest


def main(path: str) -> None:
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    orch = Orchestrator(use_presidio=False)
    human, pred = [], []
    for r in rows:
        res = orch.evaluate_fast(EvaluateRequest(prompt=r["prompt"]))
        dims = {d.dimension: d.score for d in (res.prompt_quality.dimensions if res.prompt_quality else [])}
        if dims.get("requirement_completeness") is not None:
            human.append(r["requirement_completeness"])
            pred.append(dims["requirement_completeness"])
    mae = sum(abs(h - p) for h, p in zip(human, pred)) / len(human)
    rho = spearmanr(human, pred).statistic
    print(f"n={len(human)}  completeness MAE={mae:.2f}  Spearman={rho:.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
