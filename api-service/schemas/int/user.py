from pydantic import BaseModel


class CreateUserInSchema(BaseModel):
    first_name: str
    last_name: str
    vk_id: str | None = None
    tg_id: str | None = None
