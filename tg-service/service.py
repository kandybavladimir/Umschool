import httpx
from settings import Settings


class BotAPiService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    async def get_user_by_social_site_id(self, user_id: int) -> bool:
        response = httpx.get(
            f"{self.settings.API_URL.get_secret_value()}/user/get_user/",
            params={"social_site_id": f"{user_id}"},
        )
        if response.json() is None:
            return False
        return True

    async def create_user_by_social_site_id(
        self, user_id: int, first_name: str, last_name: str
    ) -> None:
        response = httpx.post(
            f"{self.settings.API_URL.get_secret_value()}/user/register/",
            json={
                "tg_id": f"{user_id}",
                "first_name": first_name,
                "last_name": last_name,
            },
        )
        if response.status_code == 201:
            return None
        response.raise_for_status()

    async def get_user_subjects_score_by_social_site_id(self, user_id: int) -> list:
        response = httpx.get(
            f"{self.settings.API_URL.get_secret_value()}/user_subject_score/user_subjects_score/",
            params={"user_social_site_id": f"{user_id}"},
        )
        response.raise_for_status()
        return response.json()
