from typing import Literal

from pydantic import BaseModel, Field


class UsageMetadata(BaseModel):
    """Provider-reported usage. Leave None when unknown; never estimate."""
    model_id: str | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None
    latency_ms: int | None = None
    iterations: int | None = None


class EvaluateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=50_000)
    response: str | None = None
    session_id: str | None = None
    usage: UsageMetadata | None = None
    run_llm_judge: bool = False


class Finding(BaseModel):
    rule_id: str
    category: str
    severity: Literal["low", "medium", "high", "critical"]
    detector: str
    message: str
    start: int | None = None
    end: int | None = None


class PolicyResult(BaseModel):
    decision: Literal["allow", "warn", "review", "block"]
    findings: list[Finding]
    policy_version: int


class SlotResult(BaseModel):
    name: str
    required: bool
    present: bool
    confidence: float
    evidence: str | None = None


class DimensionScore(BaseModel):
    dimension: str
    score: float | None
    evaluator: str
    confidence: float | None = None
    reason: str


class IntentResult(BaseModel):
    task: str
    confidence: float
    evaluator: str


class PromptQuality(BaseModel):
    score: float | None
    band: str | None
    coverage: float = Field(description="Share of rubric weight actually scored")
    dimensions: list[DimensionScore]
    rubric_version: int


class FastEvaluation(BaseModel):
    interaction_id: str | None = None
    judge_job_id: str | None = None
    policy: PolicyResult
    intent: IntentResult | None
    slots: list[SlotResult]
    missing_requirements: list[str]
    prompt_quality: PromptQuality | None
    redacted_prompt: str
