from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError

from sqlalchemy.ext.asyncio import AsyncSession

from repositories.user import UserRepository
from schemas.int.user import CreateUserInSchema
from .base import BaseService
from models import User


class UserService(BaseService):
    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        self.session = session
        self.user_repository = UserRepository(session)

    def validate_create_user_schema(self, data: CreateUserInSchema) -> None:
        if data.vk_id is None and data.tg_id is None:
            raise HTTPException(status_code=400, detail="Unexpected social site")

    async def create_new_user(self, create_user_schema: CreateUserInSchema) -> None:
        self.validate_create_user_schema(create_user_schema)
        try:
            self.session.add(User(**create_user_schema.model_dump()))
        except SQLAlchemyError:
            raise HTTPException(status_code=201, detail="User already exists")
        return None

    async def get_user_id_by_social_site_id(self, social_site_id: str) -> int | None:
        return await self.user_repository.get_user_id_by_social_site_id(social_site_id)
