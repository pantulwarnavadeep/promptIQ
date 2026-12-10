from app.schemas.evaluation import Finding

ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}


def decide(findings: list[Finding]) -> str:
    """Deterministic decision layer. Quality scores can never override this."""
    if not findings:
        return "allow"
    worst = max(ORDER[f.severity] for f in findings)
    return {3: "block", 2: "review"}.get(worst, "warn")
