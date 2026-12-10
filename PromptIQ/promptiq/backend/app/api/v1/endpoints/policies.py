from fastapi import APIRouter, Depends

from app.core.security import Role, require_role
from app.pipeline.orchestrator import get_orchestrator

router = APIRouter()


@router.get("/rules")
def list_rules(_: dict = Depends(require_role(Role.admin))) -> dict:
    engine = get_orchestrator().policy
    return {"version": engine.version, "rules": [r.public() for r in engine.rules]}
