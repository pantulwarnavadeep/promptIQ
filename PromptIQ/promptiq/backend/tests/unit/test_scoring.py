from app.engines.scoring.aggregate import prompt_quality
from app.schemas.evaluation import DimensionScore


def _d(name, score):
    return DimensionScore(dimension=name, score=score, evaluator="t", reason="")


def test_weights_normalized(orch):
    assert abs(sum(orch.rubric.weights.values()) - 1) < 1e-9


def test_partial_coverage_reported(orch):
    pq = prompt_quality([_d("requirement_completeness", 50), _d("output_constraints", None)],
                        orch.rubric)
    assert pq.score == 50
    assert pq.coverage < 1


def test_full_score(orch):
    dims = [_d(k, 100) for k in orch.rubric.weights]
    pq = prompt_quality(dims, orch.rubric)
    assert pq.score == 100 and pq.coverage == 1 and pq.band == "excellent"
