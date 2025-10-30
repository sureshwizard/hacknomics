import os
from pathlib import Path
from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Monexa 2.0 - Demo"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 4080
    MOCK_DATA_DIR: str = str(Path(__file__).resolve().parent / "mock_data" / "json")
    # LLM/API keys (optional for production)
    OPENAI_API_KEY: str | None = None
    TTS_ENGINE: str = "pyttsx3"  # or "external"
    # Add other env vars as needed

    class Config:
        env_file = str(Path(__file__).resolve().parent.parent / ".env")

settings = Settings()
