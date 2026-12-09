
import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

WORDPRESS_URL = os.getenv(
    "WORDPRESS_URL",
    "http://localhost:8081"
).rstrip("/")

PLONE_URL = os.getenv(
    "PLONE_URL",
    "http://localhost:8080/Plone"
).rstrip("/")

REQUEST_TIMEOUT = 30
