import requests
from app.core.config import get_settings

def get_rapidapi_client():
    settings = get_settings()
    return settings.rapidapi_key