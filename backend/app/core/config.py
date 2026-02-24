from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Personal Trainer API"
    database_url: str = "sqlite:///./app.db"

    jwt_secret: str = "change_me"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    openai_api_key: str = ""

    garmin_client_id: str = ""
    garmin_client_secret: str = ""
    garmin_redirect_uri: str = "http://localhost:8000/integrations/garmin/callback"
    garmin_authorize_url: str = ""
    garmin_token_url: str = ""
    garmin_webhook_secret: str = "change_me"

    garmin_refresh_before_expiry_minutes: int = 30

    admin_api_key: str = "change_me_admin"


settings = Settings()