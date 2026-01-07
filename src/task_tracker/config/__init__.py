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
    THEME: str = "dark"  # Options: 'dark', 'light', 'auto'
    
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
    
    @classmethod
    def get_config_path(cls) -> Path:
        config_dir = Path.home() / ".task_tracker"
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir / "config.txt"
    
    @classmethod
    def load_theme(cls) -> str:
        config_file = cls.get_config_path()
        if config_file.exists():
            content = config_file.read_text().strip()
            if content in ['dark', 'light', 'auto']:
                return content
        return cls.THEME
    
    @classmethod
    def save_theme(cls, theme: str) -> None:
        if theme not in ['dark', 'light', 'auto']:
            raise ValueError("Theme must be 'dark', 'light', or 'auto'")
        config_file = cls.get_config_path()
        config_file.write_text(theme)
        cls.THEME = theme


settings = Settings()
