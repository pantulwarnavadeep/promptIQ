from fastapi import APIRouter, Depends

from app.core.config import settings
from app.core.security import current_user
from app.pipeline.orchestrator import get_orchestrator
from app.schemas.evaluation import EvaluateRequest, FastEvaluation

router = APIRouter()


@router.post("/evaluate", response_model=FastEvaluation)
async def evaluate(req: EvaluateRequest, user: dict = Depends(current_user)) -> FastEvaluation:
    """Fast path (sync): policy gate, intent, completeness, heuristics.

    If allowed and LLM evaluation requested, a judge job is queued and its
    id is returned in `judge_job_id`.
    """
    result = get_orchestrator().evaluate_fast(req)
    if settings.persist_results:
        from app.services.persistence import save_fast_evaluation  # lazy: needs DB
        result.interaction_id = save_fast_evaluation(result, req, user)
    if req.run_llm_judge and result.policy.decision != "block":
        from app.workers.enqueue import enqueue_judge  # lazy: needs Redis
        result.judge_job_id = await enqueue_judge(result.interaction_id)
    return result
