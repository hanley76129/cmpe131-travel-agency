import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    rapidapi_key: str | None = os.getenv("RAPIDAPI_KEY")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./fallback.db")

def get_settings() -> Settings:
    return Settings()