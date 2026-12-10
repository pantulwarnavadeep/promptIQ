import uuid

from app.core.config import settings
from app.db.session import SessionLocal
from app.engines.judge.judge import LLMJudge
from app.engines.recommender.recommender import Recommender
from app.llm.client import LLMClient
from app.models import Evaluation, Interaction, Recommendation


async def run_judge(ctx: dict, interaction_id: str) -> dict:
    """Slow path: LLM judge -> recommendation -> independent rescore."""
    llm = LLMClient()
    with SessionLocal() as db:
        it = db.get(Interaction, uuid.UUID(interaction_id))
        missing = [e.reason for e in db.query(Evaluation).filter_by(
            interaction_id=it.id, dimension="requirement_completeness")]

    judge = LLMJudge(llm, settings.judge_model)
    out = await judge.evaluate(it.prompt_redacted, it.task_category or "unknown", missing,
                               it.response_redacted)

    rec = await Recommender(llm, settings.recommender_model).recommend(
        it.prompt_redacted, it.task_category or "unknown", out.missing_requirements)
    rescore = await LLMJudge(llm, settings.rescore_model).evaluate(
        rec.revised_prompt, it.task_category or "unknown", [])

    with SessionLocal.begin() as db:
        for d in out.dimensions:
            db.add(Evaluation(interaction_id=it.id, score_family="prompt", dimension=d.dimension,
                              score=d.score, evaluator="llm_judge", model_id=settings.judge_model,
                              reason=d.reason, evidence=d.evidence))
        for d in out.response_quality or []:
            db.add(Evaluation(interaction_id=it.id, score_family="response",
                              dimension=d.dimension, score=d.score, evaluator="llm_judge",
                              model_id=settings.judge_model, reason=d.reason,
                              evidence=d.evidence))
        avg = lambda ds: sum(x.score for x in ds) / len(ds) if ds else None  # noqa: E731
        db.add(Recommendation(interaction_id=it.id, revised_prompt=rec.revised_prompt,
                              generator_model=settings.recommender_model,
                              rescore_model=settings.rescore_model,
                              original_score=avg(out.dimensions),
                              revised_score=avg(rescore.dimensions)))
    return {"interaction_id": interaction_id, "status": "done"}
