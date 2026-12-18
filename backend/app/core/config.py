from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "OpenClinic API"
    environment: str = "development"
    database_url: str = "sqlite:///./openclinic.db"
    jwt_secret: str = "CHANGE-ME-BEFORE-DEPLOYMENT-USE-A-LONG-RANDOM-SECRET"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 20
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

if settings.environment == "production" and settings.jwt_secret.startswith("CHANGE-ME"):
    raise RuntimeError("Set a strong JWT_SECRET before running in production")
