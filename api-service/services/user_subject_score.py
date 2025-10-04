from sqlalchemy.ext.asyncio import AsyncSession

from repositories.user_subject_score import UserSubjectScoreRepository
from schemas.ext.user_subject_score import UerSubjectsScoreExtSchema
from .base import BaseService
from models import UserSubjectScore
from schemas.int.user_subject_score import EnterUserSubjectScoreInSchema
from .user import UserService


class UserSubjectService(BaseService):
    def __init__(self, session: AsyncSession, user_service: UserService) -> None:
        self.session = session
        self.user_service = user_service
        self.user_subject_repository = UserSubjectScoreRepository(session)

    async def enter_subject_score(
        self, enter_subject_score_schema: EnterUserSubjectScoreInSchema
    ) -> None:
        user_id = await self.user_service.get_user_id_by_social_site_id(
            enter_subject_score_schema.social_site_id
        )
        self.session.add(
            UserSubjectScore(
                subject_id=enter_subject_score_schema.subject_id,
                user_id=user_id,
                score=enter_subject_score_schema.score,
            )
        )
        return None

    async def get_user_scores(
        self, social_site_id: str
    ) -> list[UerSubjectsScoreExtSchema]:
        user_id = await self.user_service.get_user_id_by_social_site_id(social_site_id)
        result = await self.user_subject_repository.get_score_by_id(user_id)
        return [
            UerSubjectsScoreExtSchema(
                subject_name=res.user_subject.name,
                score=res.score,
            )
            for res in result
        ]
