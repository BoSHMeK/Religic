from datetime import date

import uuid

from sqlalchemy import CheckConstraint, Date, Integer, String, UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.adapters.db.session import Base
from src.schemas.jews import JewsOutput


class JewsModel(Base):
    __tablename__ = 'jews'

    uid: Mapped[uuid.UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4)
    fullname: Mapped[str] = mapped_column(String, unique=True)
    money_count: Mapped[int] = mapped_column(Integer)
    circumcision: Mapped[float | None] = mapped_column(String, nullable=True)
    birthday: Mapped[date | None] = mapped_column(Date, nullable=True, default=None)
    description: Mapped[str | None] = mapped_column(String, nullable=True)

    def get_output_schema(self) -> JewsOutput:
        return JewsOutput(
            uid=self.uid,
            fullname=self.fullname,
            money_count=self.money_count,
            circumcision=self.circumcision,
            birthday=self.birthday,
            description=self.description,
        )
