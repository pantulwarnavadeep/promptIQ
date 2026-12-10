from sqlalchemy import JSON, Float, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class Evaluation(IdTimestamp, Base):
    """One row per (interaction, dimension, evaluator). Versioned for reproducibility."""
    __tablename__ = "evaluations"
    interaction_id = mapped_column(ForeignKey("interactions.id"), index=True)
    score_family: Mapped[str] = mapped_column(String(30))   # prompt|response|efficiency
    dimension: Mapped[str] = mapped_column(String(50))
    score: Mapped[float | None] = mapped_column(Float)
    confidence: Mapped[float | None] = mapped_column(Float)
    evaluator: Mapped[str] = mapped_column(String(50))     # heuristic|setfit|llm_judge|human
    model_id: Mapped[str | None] = mapped_column(String(100))
    rubric_version: Mapped[int] = mapped_column(default=1)
    templates_version: Mapped[int] = mapped_column(default=1)
    reason: Mapped[str | None] = mapped_column(Text)
    evidence: Mapped[list] = mapped_column(JSON, default=list)
