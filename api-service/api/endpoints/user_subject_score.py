from typing import Annotated

from fastapi import APIRouter, Depends
from starlette import status

from api.deps import get_user_subject_service
from schemas.int.user_subject_score import EnterUserSubjectScoreInSchema
from services.user_subject_score import UserSubjectService

router = APIRouter()

UserSubjectServiceDep = Annotated[UserSubjectService, Depends(get_user_subject_service)]


@router.post("/enter_subject_score/")
async def enter_subject_score(
    enter_subject_score_schema: EnterUserSubjectScoreInSchema,
    service: UserSubjectServiceDep,
) -> None:
    """
    Метод для ввода баллов по предмету
    """
    return await service.enter_subject_score(enter_subject_score_schema)


@router.get("/user_subjects_score/")
async def get_subject_score(
    user_social_site_id: str, service: UserSubjectServiceDep
) -> list:
    """
    Метод для получения баллов по всем предметам
    """
    return await service.get_user_scores(user_social_site_id)
