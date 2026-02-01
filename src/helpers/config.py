from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
import json

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    APP_NAME: str
    APP_VERSION: str
    OPENAI_API_KEY: str
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE_MB: int
    FILE_DEFAULT_CHUNCK_SIZE: int

    @field_validator("FILE_ALLOWED_TYPES", mode="before")
    def parse_file_allowed_types(cls, v):
        if isinstance(v, str):
            return json.loads(v)
        return v


def get_settings():
    return Settings()
