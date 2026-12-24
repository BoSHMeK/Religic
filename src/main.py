import uvicorn
from fastapi import APIRouter, FastAPI

from src.config import APP_VERSION, settings
from src.routers import *

import fastapi_swagger_dark as fsd

# try:
#     with open('animal.json', 'r') as f:
#         content = f.read()
# except FileNotFoundError:
#     print("Файл не найден")
#     with open('animal.json', 'w') as f:
#         obj = {
#             "Коровы": [],
#             "Овцы": []
#         }
#         json.dump(obj,f, ensure_ascii=False, indent=4)


app=FastAPI(
    title='Синагога',
    version=APP_VERSION,
    docs_url=f'{settings.BASE_ROUTE_PATH}/docs',
    openapi_url=f'{settings.BASE_ROUTE_PATH}/openapi.json'
)

router=APIRouter(prefix=f'{settings.BASE_ROUTE_PATH}')

fsd.install(router, path="/dark-docs")

# router.include_router(sheep.router)

# router.include_router(cow.router)

app.include_router(router)

if __name__ == '__main__':
    uvicorn.run(
        'src.main:app',
        host='localhost',
        port=8000,
        reload=True
    )

# Сделать реализацию ручек, всю логику вынести в сервисы
# Сделать что-бы всё работало
# Сделать запуск БД