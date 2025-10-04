from models import User
from repositories.base import BaseRepository
from sqlalchemy import or_, select


class UserRepository(BaseRepository[User]):
    async def get_user_id_by_social_site_id(self, social_site_id: str) -> int | None:
        statement = select(User.id).where(
            or_(
                User.tg_id == social_site_id,
                User.vk_id == social_site_id,
            )
        )
        return await self.one_or_none(statement)
