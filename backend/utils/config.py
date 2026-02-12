import os
from pathlib import Path

from dotenv import load_dotenv

_load_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_load_path)

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# URL Mini App для кнопки Web App (заглушка — подставить свой при деплое)
MINI_APP_LIST_URL = os.getenv("MINI_APP_LIST_URL", "https://example.com/list")
