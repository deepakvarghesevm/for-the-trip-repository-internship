from __future__ import annotations

import os


class Config:
    """Base Flask configuration, with database settings reserved for later use."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "development-only-change-me")
    DEBUG = os.environ.get("FLASK_DEBUG", "false").strip().lower() in {"1", "true", "yes"}

    # PostgreSQL/SQLAlchemy configuration is read for future integration only.
    # No engine is created and no database connection is attempted here.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
