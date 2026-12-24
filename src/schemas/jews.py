

from datetime import date
import uuid

from pydantic import BaseModel, Field, field_validator


class JewsCreate(BaseModel):
    fullname: str = Field(default="", min_length=3, description="Имя маленького еврейчика") 
    money_count: int = Field(default=0.0, ge=0, description="Богатство маленького еврейчика")
    circumcision: float | None = Field(default=None, ge=0, description="Длина обрезания маленького еврейчика")
    birthday: date | None = Field(default=None, description="День становления мааленького еврейчика")


class JewsOutput(BaseModel):
    uid: uuid.UUID = Field(description="Номер маленького еврейчика")
    fullname: str = Field(default="", min_length=3, description="Имя маленького еврейчика") 
    money_count: int = Field(default=0.0, ge=0, description="Богатство маленького еврейчика")
    circumcision: float | None = Field(default=None, ge=0, description="Длина обрезания маленького еврейчика")
    birthday: date | None = Field(default=None, description="День становления мааленького еврейчика")

    age: int | None = Field(default=None, description="Возраст мааленького еврейчика")

    @property
    def age(self) -> int:
        today = date.today()
        return today.year - self.birthday_date.year - (
            (today.month, today.day) < (self.birthday_date.month, self.birthday_date.day)
        )


class JewsUpdate(BaseModel):
    uid: uuid.UUID = Field(description="Номер маленького еврейчика")
    fullname: str | None = Field(
        default=None,
        min_length=3,
        description="Обнолённое имя маленького еврейчика"
    ) 
    money_count: int | None = Field(
        default=None,
        ge=0,
        description="Обнолённое богатство маленького еврейчика"
    )
    circumcision: float | None = Field(
        default=None,
        ge=0,
        description="Обнолённая длина обрезания маленького еврейчика"
    )
    birthday: date | None = Field(
        default=None,
        description="Обнолённый день становления мааленького еврейчика"
    )


class JewsFilter(BaseModel):
    search_string: str

    money_count_from: int | None

    money_count_to: int | None

    circumcision_from: float | None

    circumcision_to: float | None

    birthday_from: date | None

    birthday_to: date | None

# И добаить в роутеры
