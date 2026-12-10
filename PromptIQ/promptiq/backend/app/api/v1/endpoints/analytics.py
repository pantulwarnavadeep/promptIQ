"""Aggregate analytics. Manager views are team-level by default."""
from fastapi import APIRouter, Depends

from app.core.security import Role, current_user, require_role

router = APIRouter()


@router.get("/me")
def my_stats(user: dict = Depends(current_user)) -> dict:
    # TODO: avg prompt quality, dimension breakdown, iterations/task, trends
    return {"user": user["sub"], "todo": "query evaluations table"}


@router.get("/team/{team_id}")
def team_stats(team_id: str, _: dict = Depends(require_role(Role.manager, Role.admin))) -> dict:
    # TODO: aggregated only (min group size k>=5 to avoid re-identification)
    return {"team": team_id, "todo": "aggregate query"}
