import os
from pathlib import Path
from dotenv import load_dotenv

basedir = Path(__file__).parent.parent
load_dotenv(basedir / ".env")


class Config:
    SECRET_KEY: str = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    ADMIN_PASSWORD: str = os.environ.get("ADMIN_PASSWORD", "change-me")

    SQLALCHEMY_DATABASE_URI: str = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{basedir / 'instance' / 'portfolio.db'}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False

    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    UPLOAD_FOLDER: Path = basedir / "instance" / "uploads"
    MAX_CONTENT_LENGTH: int = 5 * 1024 * 1024  # 5MB
