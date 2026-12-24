from datetime import datetime
import uuid

from click import DateTime
from sqlalchemy import UUID, ForeignKey, Integer, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from src.adapters.db.session import Base


class PrayerModel(Base):
    __tablename__ = 'prayer'

    uid: Mapped[uuid.UUID] = mapped_column(UUID, primary_key=True, default=uuid.uuid4)
    jews_uid: Mapped[uuid.UUID | None] = mapped_column(UUID, ForeignKey('jews.uid', ondelete='SET NULL'), nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    text: Mapped[str] = mapped_column(String)
    acapella: Mapped[bool] = mapped_column(Boolean, default=True)

    def get_output_schema(self):
        return 
