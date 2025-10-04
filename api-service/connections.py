from asyncio import shield
from typing import AsyncGenerator
from sqlalchemy.exc import DBAPIError
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)
from sqlalchemy.orm import declarative_base
from settings import Settings


Base = declarative_base()
settings = Settings()


class DBEngine:
    def __init__(self, settings: Settings):
        self.settings = settings

    def get_async_engine(self) -> AsyncEngine:
        return create_async_engine(
            self.settings.db_url,
            connect_args={
                "server_settings": {"application_name": self.settings.APP_NAME_DB}
            },
            echo=True,
        )


class GetSession:
    def __init__(self, async_engine: AsyncEngine, settings: Settings):
        self.async_engine = async_engine
        self.settings = settings

    async def __call__(self) -> AsyncGenerator[AsyncSession, None]:
        create_async_session = async_sessionmaker(
            self.async_engine, expire_on_commit=False
        )
        session = create_async_session()
        try:
            yield session
            await session.commit()
        except DBAPIError:
            await session.rollback()
            raise
        except Exception as e:
            await session.rollback()
            raise
        finally:
            if session:
                await shield(session.close())


async_engine = DBEngine(settings=settings).get_async_engine()
get_session = GetSession(async_engine=async_engine, settings=settings)
