from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class PolicyFinding(IdTimestamp, Base):
    __tablename__ = "policy_findings"
    interaction_id = mapped_column(ForeignKey("interactions.id"), index=True)
    rule_id: Mapped[str] = mapped_column(String(50))
    category: Mapped[str] = mapped_column(String(50), index=True)
    severity: Mapped[str] = mapped_column(String(20))
    detector: Mapped[str] = mapped_column(String(30))     # regex|keyword|presidio|llm
    message: Mapped[str] = mapped_column(Text)
    policy_version: Mapped[int] = mapped_column(default=1)
    review_status: Mapped[str] = mapped_column(String(20), default="open")  # open|confirmed|dismissed
    reviewer_id: Mapped[str | None] = mapped_column(String(100))
