from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file="../.env", extra="ignore")
    APP_NAME_DB: str = "USER_SERVICE_ASYNC"
    DATABASE_URL: SecretStr
    BOT_TOKEN: SecretStr
    SERVICE_DB_CREDENTIALS: SecretStr
    API_URL: SecretStr

    @property
    def db_url(self) -> str:
        return (
            self.DATABASE_URL.get_secret_value()
            % self.SERVICE_DB_CREDENTIALS.get_secret_value()
        )

    @property
    def bot_token(self) -> str:
        return self.BOT_TOKEN.get_secret_value()
