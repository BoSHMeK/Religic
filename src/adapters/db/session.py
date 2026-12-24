import json
from functools import partial
from typing import Final

from alembic.environment import Any
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from src.config import settings

# Custom serializer with ensure_ascii=False
utf8_serializer = partial(json.dumps, ensure_ascii=False)

if settings.DB.SQLALCHEMY_DATABASE_URI_ASYNC is None:
    raise Exception('Failed to get SQLALCHEMY_DATABASE_URI_ASYNC')

engine: Final[AsyncEngine] = create_async_engine(
    url=settings.DB.SQLALCHEMY_DATABASE_URI_ASYNC,
    echo=settings.DB.POSTGRES_DB_ECHO,
    json_serializer=utf8_serializer
)
async_session_maker: Final[async_sessionmaker[AsyncSession]] = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)

if engine.dialect.name  == 'sqlite':
    @event.listens_for(engine.sync_engine, 'connect')
    def set_sqlite_pragma(dbapi_connection: Any, connection_record: Any) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute('PRAGMA foreign_keys=ON')
        cursor.close()

class Base(DeclarativeBase):
    pass
