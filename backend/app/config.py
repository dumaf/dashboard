import os
from datetime import timedelta

from dotenv import load_dotenv

load_dotenv()


def _require(key):
    """Read an env var or crash immediately with a clear message."""
    try:
        return os.environ[key]
    except KeyError:
        raise RuntimeError(
            f"Missing required environment variable: {key}. "
            f"Check your .env file against .env.example."
        )


class Config:
    # ── Flask ────────────────────────────────────────────────────────────────
    SECRET_KEY = _require("SECRET_KEY")
    JWT_SECRET_KEY = _require("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(
        minutes=int(_require("JWT_ACCESS_TOKEN_EXPIRES_MINUTES"))
    )
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(
        days=int(_require("JWT_REFRESH_TOKEN_EXPIRES_DAYS"))
    )

    # ── Malcolm ──────────────────────────────────────────────────────────────
    MALCOLM_URL = _require("MALCOLM_URL").rstrip("/")
    MALCOLM_USER = _require("MALCOLM_USER")
    MALCOLM_PASS = _require("MALCOLM_PASS")
    MALCOLM_VERIFY_SSL = _require("MALCOLM_VERIFY_SSL").lower() == "true"

    # ── Server ───────────────────────────────────────────────────────────────
    FLASK_HOST = _require("FLASK_HOST")
    FLASK_PORT = int(_require("FLASK_PORT"))
    FLASK_DEBUG = _require("FLASK_DEBUG").lower() == "true"
