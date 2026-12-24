from datetime import datetime
import uuid

from click import DateTime
from pydantic import BaseModel, Field, field_validator


class JewsCreate(BaseModel):
    jews_uid: uuid.UUID = Field(default=0, description="ID богатого еврея")
    text: str | None = Field(default=None, min_length=14, description="Текст молитвы богатого еврея")
    acapella: bool = Field(description="Акапелла богатого еврея")


    
class JewsOutput(BaseModel):
    uid: uuid.UUID = Field(description="ID богатого еврея")
    jews_uid: uuid.UUID = Field (description="ID богатого еврея")
    created_date: datetime = Field(description="День становления мааленького еврейчика")
    text: str | None = Field(description="Текст молитвы богатого еврея")
    acapella: bool = Field(description="Акапелла богатого еврея")
    

    
class JewsUpdate(BaseModel):
    uid: uuid.UUID = Field(description="Обновлённый ID богатого еврея")
    jews_uid: uuid.UUID | None = Field(default=0, description="ID богатого еврея")
    text: str | None = Field(
        default=None,
        min_length=14,
        description="Обновлённый текст молитвы богатого еврея"
        )
    acapella: bool | None = Field(default=None, description="Обновлённая акапелла богатого еврея")
   


class JewsFilter(BaseModel):
    jews_uid: list[uuid.UUID] | None = Field(default=None, description="UUID еврея для фильтра")
    created_date_from: datetime | None = Field(description="День становления мааленького еврейчика")
    created_date_to: datetime | None = Field(description="День становления мааленького еврейчика")
    text_from: str | None = Field(default=None, description="Текст молитвы богатого еврея")
    text_to: str | None = Field(default=None, description="Текст молитвы богатого еврея")
    acapella_from: bool | None = Field(default=None, description="Акапелла богатого еврея")
    acapella_to: bool | None = Field(default=None, description="Акапелла богатого еврея")
