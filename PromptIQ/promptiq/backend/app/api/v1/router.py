from fastapi import APIRouter

from app.api.v1.endpoints import analytics, evaluate, health, policies

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(evaluate.router, tags=["evaluate"])
api_router.include_router(policies.router, prefix="/policies", tags=["policies"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
