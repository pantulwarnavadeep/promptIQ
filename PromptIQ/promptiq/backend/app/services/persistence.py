from app.db.session import SessionLocal
from app.models import Evaluation, Interaction, PolicyFinding
from app.schemas.evaluation import EvaluateRequest, FastEvaluation


def save_fast_evaluation(res: FastEvaluation, req: EvaluateRequest, user: dict) -> str:
    """Persist redacted text + versioned scores. Raw prompt is NOT stored."""
    u = req.usage
    with SessionLocal.begin() as db:
        it = Interaction(
            session_id=req.session_id,
            prompt_redacted=res.redacted_prompt,
            task_category=res.intent.task if res.intent else None,
            model_id=u.model_id if u else None,
            input_tokens=u.input_tokens if u else None,
            output_tokens=u.output_tokens if u else None,
            cost_usd=u.cost_usd if u else None,
            latency_ms=u.latency_ms if u else None,
            meta={"user": user.get("sub")},
        )
        db.add(it)
        db.flush()
        for f in res.policy.findings:
            db.add(PolicyFinding(interaction_id=it.id, rule_id=f.rule_id, category=f.category,
                                 severity=f.severity, detector=f.detector, message=f.message,
                                 policy_version=res.policy.policy_version))
        if res.prompt_quality:
            for d in res.prompt_quality.dimensions:
                db.add(Evaluation(interaction_id=it.id, score_family="prompt",
                                  dimension=d.dimension, score=d.score, confidence=d.confidence,
                                  evaluator=d.evaluator, reason=d.reason,
                                  rubric_version=res.prompt_quality.rubric_version))
        return str(it.id)
