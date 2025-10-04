from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from connections import get_session
from services.user import UserService
from services.user_subject_score import UserSubjectService


async def get_user_service(
    session: AsyncSession = Depends(get_session),
):
    return UserService(session)


async def get_user_subject_service(
    session: AsyncSession = Depends(get_session),
    user_service: UserService = Depends(get_user_service),
):
    return UserSubjectService(session, user_service)
