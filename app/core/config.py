from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/library_db"
    DATABASE_ECHO: bool = True
    SECRET_KEY: str = "super-secret-key-for-lab"  

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()