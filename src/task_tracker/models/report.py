"""Standup report model definition."""

from dataclasses import dataclass
from datetime import date
from typing import List

from .task import Task


@dataclass
class StandupReport:
    """Standup report data model."""
    report_date: date
    yesterday_date: date
    completed_tasks: List[Task]
    pending_tasks: List[Task]
    
    @property
    def has_completed_tasks(self) -> bool:
        """Check if there are completed tasks."""
        return len(self.completed_tasks) > 0
    
    @property
    def has_pending_tasks(self) -> bool:
        """Check if there are pending tasks."""
        return len(self.pending_tasks) > 0
    
    @property
    def backlog_tasks(self) -> List[Task]:
        """Get only backlog tasks (older pending tasks)."""
        return [task for task in self.pending_tasks if task.is_backlog(self.report_date)]
    
    @property
    def today_tasks(self) -> List[Task]:
        """Get only today's tasks (created today)."""
        return [task for task in self.pending_tasks if not task.is_backlog(self.report_date)]
