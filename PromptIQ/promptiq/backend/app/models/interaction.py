from sqlalchemy import JSON, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class Interaction(IdTimestamp, Base):
    """One prompt (+ optional response). Stores REDACTED text by default."""
    __tablename__ = "interactions"
    org_id = mapped_column(ForeignKey("orgs.id"), nullable=True)
    user_id = mapped_column(ForeignKey("users.id"), nullable=True)
    session_id: Mapped[str | None] = mapped_column(String(100), index=True)
    turn_index: Mapped[int] = mapped_column(Integer, default=0)
    source: Mapped[str] = mapped_column(String(30), default="web")  # web|extension|gateway
    prompt_redacted: Mapped[str] = mapped_column(Text)
    response_redacted: Mapped[str | None] = mapped_column(Text)
    task_category: Mapped[str | None] = mapped_column(String(50), index=True)
    model_id: Mapped[str | None] = mapped_column(String(100))
    input_tokens: Mapped[int | None]
    output_tokens: Mapped[int | None]
    cost_usd: Mapped[float | None]
    latency_ms: Mapped[int | None]
    task_success: Mapped[bool | None]
    meta: Mapped[dict] = mapped_column(JSON, default=dict)
