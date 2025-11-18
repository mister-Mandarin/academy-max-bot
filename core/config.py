from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    BOT_TOKEN: str
    APP_MODE: str
    # TEMP_DIR: str = "temp/"

    class Config:
        env_file = ".env"


config = Settings()
