import uvicorn
from fastapi import APIRouter, FastAPI

from src.config import settings
from src.routers import sheep

app=FastAPI(
    title='Синагога',
    docs_url=f'{settings.BASE_ROUTE_PATH}/docs',
    openapi_url=f'{settings.BASE_ROUTE_PATH}/openapi.json'
)

router=APIRouter(prefix=f'{settings.BASE_ROUTE_PATH}')

router.include_router(sheep.router)

app.include_router(router)

if __name__ == '__main__':
    uvicorn.run(
        'src.main:app',
        host='localhost',
        port=8000,
        reload=True
    )
