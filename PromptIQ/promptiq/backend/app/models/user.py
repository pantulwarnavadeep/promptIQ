from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models._mixins import IdTimestamp


class Org(IdTimestamp, Base):
    __tablename__ = "orgs"
    name: Mapped[str] = mapped_column(String(200))
    retention_days: Mapped[int] = mapped_column(default=90)


class User(IdTimestamp, Base):
    __tablename__ = "users"
    org_id = mapped_column(ForeignKey("orgs.id"))
    external_id: Mapped[str] = mapped_column(String(200), unique=True)
    role: Mapped[str] = mapped_column(String(20), default="employee")
    team: Mapped[str | None] = mapped_column(String(100))
