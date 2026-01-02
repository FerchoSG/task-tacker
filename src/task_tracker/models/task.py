from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    PENDING = "PENDING"
    DONE = "DONE"


@dataclass
class Task:
    id: int
    content: str
    status: TaskStatus
    created_date: date
    completed_date: Optional[date] = None
    
    def is_backlog(self, reference_date: date) -> bool:
        return self.created_date < reference_date
    
    def is_completed(self) -> bool:
        return self.status == TaskStatus.DONE
    
    def is_pending(self) -> bool:
        return self.status == TaskStatus.PENDING
