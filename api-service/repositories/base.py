import abc
import logging
from typing import Any, Generic, Iterable, Optional, Sequence, TypeVar

from sqlalchemy import Result
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import Delete, Select, Update
from sqlalchemy.sql.dml import ReturningDelete

logger = logging.getLogger("api")

T = TypeVar("T")


class BaseRepository(abc.ABC, Generic[T]):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, obj: T) -> T:
        self.session.add(obj)
        await self.session.flush()
        await self.session.refresh(obj)
        return obj

    async def bulk_save(self, objs: list[T]) -> None:
        self.session.add_all(objs)

    async def one_or_none(self, statement: Select) -> Optional[Any]:
        return (await self.session.execute(statement)).scalars().one_or_none()

    async def all(self, statement: Select | ReturningDelete) -> Iterable[Any]:
        return (await self.session.execute(statement)).scalars().all()

    async def all_unique(self, statement: Select) -> Sequence[Result]:
        result = await self.session.execute(statement)
        return result.scalars().unique().all()

    async def execute(self, statement: Select | Update | Delete) -> Result[Any]:
        return await self.session.execute(statement)

    async def save_all(self, objects: list[T]) -> None:
        self.session.add_all(objects)
        await self.session.flush(objects)

    async def first(self, statement: Select) -> Optional[Result]:
        return (await self.session.execute(statement)).scalars().first()

    async def remove(self, obj: T) -> None:
        await self.session.delete(obj)

    async def update(self, obj: T, **fields: dict[str, Any]) -> T:
        for key, value in fields.items():
            if hasattr(obj, key):
                setattr(obj, key, value)

        return await self.save(obj)
