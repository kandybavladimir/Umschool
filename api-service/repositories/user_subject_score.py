from sqlalchemy.orm import selectinload

from models import UserSubjectScore, Subject
from repositories.base import BaseRepository
from sqlalchemy import select


class UserSubjectScoreRepository(BaseRepository[UserSubjectScore]):
    async def get_score_by_id(self, user_id: int) -> list[UserSubjectScore]:
        statement = (
            select(UserSubjectScore)
            .options(selectinload(UserSubjectScore.user_subject))
            .where(UserSubjectScore.user_id == user_id)
        )
        return await self.all(statement)
