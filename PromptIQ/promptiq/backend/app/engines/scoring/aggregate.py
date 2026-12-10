from pathlib import Path

import yaml

from app.schemas.evaluation import DimensionScore, PromptQuality


class Rubric:
    def __init__(self, path: Path) -> None:
        cfg = yaml.safe_load(Path(path).read_text())
        self.version: int = cfg["version"]
        w = {k: v["weight"] for k, v in cfg["prompt_quality"].items()}
        total = sum(w.values())
        self.weights = {k: v / total for k, v in w.items()}  # normalized to 1
        self.bands: dict[str, list[float]] = cfg["score_bands"]

    def band(self, score: float | None) -> str | None:
        if score is None:
            return None
        return next(b for b, (lo, hi) in self.bands.items() if lo <= score < hi)


def prompt_quality(dims: list[DimensionScore], rubric: Rubric) -> PromptQuality:
    """S = sum(w_i * s_i) over scored dims, renormalized; `coverage` reports how much
    of the rubric was actually scored so partial scores are never passed off as full."""
    scored = {d.dimension: d.score for d in dims
              if d.score is not None and d.dimension in rubric.weights}
    coverage = sum(rubric.weights[k] for k in scored)
    score = (sum(rubric.weights[k] * v for k, v in scored.items()) / coverage
             if coverage > 0 else None)
    score = round(score, 1) if score is not None else None
    return PromptQuality(score=score, band=rubric.band(score), coverage=round(coverage, 3),
                         dimensions=dims, rubric_version=rubric.version)
