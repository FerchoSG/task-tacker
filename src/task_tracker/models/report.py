from dataclasses import dataclass
from datetime import date
from typing import List

from .task import Task


@dataclass
class StandupReport:
    report_date: date
    yesterday_date: date
    completed_tasks: List[Task]
    pending_tasks: List[Task]
    
    @property
    def has_completed_tasks(self) -> bool:
        return len(self.completed_tasks) > 0
    
    @property
    def has_pending_tasks(self) -> bool:
        return len(self.pending_tasks) > 0
    
    @property
    def backlog_tasks(self) -> List[Task]:
        return [task for task in self.pending_tasks if task.is_backlog(self.report_date)]
    
    @property
    def today_tasks(self) -> List[Task]:
        return [task for task in self.pending_tasks if not task.is_backlog(self.report_date)]
