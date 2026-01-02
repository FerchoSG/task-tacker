"""Configuration settings for the Task Tracker application."""

import os
from pathlib import Path
from typing import Optional


class Settings:
    """Application configuration settings."""
    
    # Database settings
    DB_NAME: str = "tasks.db"
    DB_PATH: Optional[Path] = None
    
    # Application settings
    APP_NAME: str = "Daily Standup Task Manager"
    APP_VERSION: str = "1.0.0"
    
    # Date format settings
    DATE_FORMAT: str = "%Y-%m-%d"
    DISPLAY_DATE_FORMAT: str = "%B %d, %Y"
    
    # UI settings
    REPORT_WIDTH: int = 58
    RETRO_STYLE: bool = True
    
    # Logging settings
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[Path] = None
    
    @classmethod
    def get_db_path(cls) -> Path:
        """Get the database path, defaulting to current directory."""
        if cls.DB_PATH:
            return cls.DB_PATH
        return Path.cwd() / cls.DB_NAME
    
    @classmethod
    def set_db_path(cls, path: Path) -> None:
        """Set a custom database path."""
        cls.DB_PATH = path


# Global settings instance
settings = Settings()
