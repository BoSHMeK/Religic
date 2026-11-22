from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

sheep_list = ["Раз овечка", "Два овечка", "Три овечка"]


router=APIRouter(prefix='/sheep')

class Sheep(BaseModel):
    id: int
    name: str
    description: str

class Sheep2(BaseModel):
    Количесто: int
    Вид: Literal["Крова", "Свинья", "Овца", "Овцебык", ""]
    Размер: str


class Sheep3(BaseModel):
    Рога: str
    Копыта: str
    Шерсть: str

# Сделать ещё пару ручек куда будут вкидываться разные схемы


@router.get('/')
async def get_sheep():
    return sheep_list


@router.post('/')
async def post_create_sheep(body: Sheep):
    sheep_list.append(body)
    return sheep_list


#uv run -m src.main