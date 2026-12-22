from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    bot_token: str
    tmdb_api_key: str
    omdb_api_key: str
    tmdb_image_base: str = "https://image.tmdb.org/t/p"
    tmdb_lang: str = "ru-RU"
    class Config:
        env_file = ".env"

settings = Settings()
