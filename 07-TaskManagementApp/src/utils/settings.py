from pydantic_settings import BaseSettings, SettingsConfigDict


# Reads app settings (like the DB URL) from the .env file.
class Settings(BaseSettings):
    # Load values from .env and ignore any extra keys not listed here.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # PostgreSQL URL: postgresql://user:password@host:port/database_name
    DB_CONNECTION: str
    SECRET_KEY: str
    ALGORITHM: str
    EXP_TIME: int


# Use this object anywhere you need a setting from .env.
settings = Settings()