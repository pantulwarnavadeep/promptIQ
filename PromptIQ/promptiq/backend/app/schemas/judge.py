"""Structured output schema the LLM judge MUST return (validated)."""
from pydantic import BaseModel, Field


class JudgeDimension(BaseModel):
    dimension: str
    score: int = Field(ge=0, le=100)
    evidence: list[str] = Field(default_factory=list, description="Quoted spans from prompt")
    reason: str


class JudgeOutput(BaseModel):
    dimensions: list[JudgeDimension]
    missing_requirements: list[str]
    response_quality: list[JudgeDimension] | None = None


class Recommendation(BaseModel):
    revised_prompt: str
    changes: list[str]
    placeholders: list[str] = Field(
        default_factory=list,
        description="Info the user must fill in; never invented facts")
