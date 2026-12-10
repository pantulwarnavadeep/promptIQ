from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class AuditLog(IdTimestamp, Base):
    """Every access to employee-level data is logged."""
    __tablename__ = "audit_log"
    actor_id: Mapped[str] = mapped_column(String(100))
    action: Mapped[str] = mapped_column(String(50))
    target: Mapped[str] = mapped_column(String(200))
