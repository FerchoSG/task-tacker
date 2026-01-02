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

    @classmethod
    def from_db_row(cls, row: tuple) -> "Task":
        return cls(
            id=row[0],
            content=row[1],
            status=TaskStatus(row[2]),
            created_date=date.fromisoformat(row[3]),
            completed_date=date.fromisoformat(row[4]) if row[4] else None
        )
    
    def is_backlog(self, reference_date: date) -> bool:
        return self.created_date < reference_date
    
    def is_completed(self) -> bool:
        return self.status == TaskStatus.DONE
    
    def is_pending(self) -> bool:
        return self.status == TaskStatus.PENDING
