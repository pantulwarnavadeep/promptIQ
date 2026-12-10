"""Inter-annotator agreement: weighted kappa per dimension (expects a1_/a2_ prefixed fields)."""
import json
import sys
from pathlib import Path

from sklearn.metrics import cohen_kappa_score

DIMS = ["requirement_completeness", "context_sufficiency", "clarity",
        "task_definition", "output_constraints"]


def to_bin(x: float) -> int:
    return min(int(x // 25), 4)  # 0-100 -> 5 ordinal bins


def main(path: str) -> None:
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    for d in DIMS:
        a = [to_bin(r[f"a1_{d}"]) for r in rows]
        b = [to_bin(r[f"a2_{d}"]) for r in rows]
        print(f"{d:28s} kappa_w = {cohen_kappa_score(a, b, weights='quadratic'):.3f}")


if __name__ == "__main__":
    main(sys.argv[1])
