from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    database_url: str

    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    email_host: str
    email_port: int
    email_user: str
    email_pass: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()