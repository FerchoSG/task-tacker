"""
Daily Standup Task Manager - A CLI application for managing daily tasks.

This package provides a complete task management system with:
- Task CRUD operations
- Daily standup report generation
- Backlog tracking
- Retro terminal UI
"""

from .config import settings
from .models import Task, TaskStatus, StandupReport
from .repositories import TaskRepository
from .services import TaskService
from .formatters import ReportFormatter

__version__ = settings.APP_VERSION
__all__ = [
    "Task",
    "TaskStatus",
    "StandupReport",
    "TaskRepository",
    "TaskService",
    "ReportFormatter",
    "settings",
]
