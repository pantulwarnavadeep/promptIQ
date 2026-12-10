from app.schemas.evaluation import DimensionScore, SlotResult


def completeness(slots: list[SlotResult], evaluator: str) -> tuple[DimensionScore, list[str]]:
    required = [s for s in slots if s.required]
    missing = [s.name for s in required if not s.present]
    if not required:
        return DimensionScore(dimension="requirement_completeness", score=None,
                              evaluator=evaluator, reason="No required slots for task."), []
    score = 100 * sum(1 for s in required if s.present) / len(required)
    reason = ("All required details present." if not missing
              else f"Missing required details: {', '.join(missing)}.")
    conf = sum(s.confidence for s in required) / len(required)
    return DimensionScore(dimension="requirement_completeness", score=round(score, 1),
                          evaluator=evaluator, confidence=round(conf, 3), reason=reason), missing


_CONSTRAINT_SLOTS = {"tone", "length", "output_format", "constraints", "audience"}


def output_constraints(slots: list[SlotResult], evaluator: str) -> DimensionScore:
    relevant = [s for s in slots if s.name in _CONSTRAINT_SLOTS]
    if not relevant:
        return DimensionScore(dimension="output_constraints", score=None, evaluator=evaluator,
                              reason="Task has no output-constraint slots.")
    present = [s.name for s in relevant if s.present]
    score = 100 * len(present) / len(relevant)
    reason = (f"States: {', '.join(present)}." if present else "No output constraints stated.")
    return DimensionScore(dimension="output_constraints", score=round(score, 1),
                          evaluator=evaluator, confidence=0.5, reason=reason)
