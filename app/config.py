import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ["SECRET_KEY"]

    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_NAME = os.getenv("DB_NAME", "maxsecure_db")
    DB_USER = os.getenv("DB_USER", "maxsecure_app")
    DB_PASSWORD = os.environ["DB_PASSWORD"]

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = (
        os.getenv("COOKIE_SECURE", "false").lower() == "true"
    )

    MAX_CONTENT_LENGTH = 1024 * 1024

    DEBUG = False
    TESTING = False
