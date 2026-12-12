from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    APP_NAME: str = "Smart Image Standardizer"
    REDIS_URL: str = "redis://localhost:6379/0"
    DATA_ROOT: str = "/data"
    UPLOAD_DIR: str = "/data/uploads"
    OUTPUT_DIR: str = "/data/outputs"
    WEIGHTS_DIR: str = "/data/weights"
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5173"
    USE_ESRGAN: bool = False

    class Config:
        env_file = ".env"

settings = Settings()

# ساخت خودکار پوشه‌ها در صورت عدم وجود
for d in (settings.UPLOAD_DIR, settings.OUTPUT_DIR, settings.WEIGHTS_DIR):
    os.makedirs(d, exist_ok=True)