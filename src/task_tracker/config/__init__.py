import os
from pathlib import Path
from typing import Optional


class Settings:
    DB_NAME: str = "tasks.db"
    DB_PATH: Optional[Path] = None
    APP_NAME: str = "Daily Standup Task Manager"
    APP_VERSION: str = "0.1.0"
    DATE_FORMAT: str = "%Y-%m-%d"
    DISPLAY_DATE_FORMAT: str = "%B %d, %Y"
    REPORT_WIDTH: int = 58
    RETRO_STYLE: bool = True
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: Optional[Path] = None
    
    @classmethod
    def get_db_path(cls) -> Path:
        if cls.DB_PATH:
            return cls.DB_PATH
        db_dir = Path.home() / ".task_tracker"
        db_dir.mkdir(parents=True, exist_ok=True)
        return db_dir / cls.DB_NAME
    
    @classmethod
    def set_db_path(cls, path: Path) -> None:
        cls.DB_PATH = path


settings = Settings()
