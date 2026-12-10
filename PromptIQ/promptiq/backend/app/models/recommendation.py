from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class Recommendation(IdTimestamp, Base):
    __tablename__ = "recommendations"
    interaction_id = mapped_column(ForeignKey("interactions.id"), index=True)
    revised_prompt: Mapped[str] = mapped_column(Text)
    generator_model: Mapped[str] = mapped_column(String(100))
    rescore_model: Mapped[str | None] = mapped_column(String(100))
    original_score: Mapped[float | None]
    revised_score: Mapped[float | None]
    user_action: Mapped[str | None] = mapped_column(String(20))  # accepted|edited|rejected
