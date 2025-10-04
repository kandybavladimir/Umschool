from typing import Annotated

from fastapi import APIRouter, Depends
from starlette import status

from api.deps import get_user_service
from schemas.int.user import CreateUserInSchema
from services.user import UserService

router = APIRouter()

UserServiceDep = Annotated[UserService, Depends(get_user_service)]


@router.post("/register/")
async def create_new_user(
    create_user_schema: CreateUserInSchema, service: UserServiceDep
) -> None:
    """
    Метод для регистрации пользователей
    """
    return await service.create_new_user(create_user_schema)


@router.get("/get_user/")
async def get_user(social_site_id: str, service: UserServiceDep) -> None:
    """
    Метод для поиска пользователей
    """
    return await service.get_user_id_by_social_site_id(social_site_id)
