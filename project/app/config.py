from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Stripe
    STRIPE_SECRET_KEY: str
    STRIPE_WEBHOOK_SECRET: str

    # Mobile Money
    OM_API_KEY: str
    MTN_API_USER: str
    MTN_API_KEY: str

    # Google Drive
    GOOGLE_DRIVE_API_KEY: str

    # App
    APP_NAME: str = "Fullstack FastAPI Store"
    DEBUG: bool = True

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

print(settings.DATABASE_URL)