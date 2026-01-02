"""Task model definition."""

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """Task status enumeration."""
    PENDING = "PENDING"
    DONE = "DONE"


@dataclass
class Task:
    """Task data model."""
    id: int
    content: str
    status: TaskStatus
    created_date: date
    completed_date: Optional[date] = None

    @classmethod
    def from_db_row(cls, row: tuple) -> "Task":
        """
        Create Task instance from database row.
        
        Args:
            row: Database row tuple (id, content, status, created_date, completed_date)
            
        Returns:
            Task instance
        """
        return cls(
            id=row[0],
            content=row[1],
            status=TaskStatus(row[2]),
            created_date=date.fromisoformat(row[3]),
            completed_date=date.fromisoformat(row[4]) if row[4] else None
        )
    
    def is_backlog(self, reference_date: date) -> bool:
        """Check if task is backlog (created before reference date)."""
        return self.created_date < reference_date
    
    def is_completed(self) -> bool:
        """Check if task is completed."""
        return self.status == TaskStatus.DONE
    
    def is_pending(self) -> bool:
        """Check if task is pending."""
        return self.status == TaskStatus.PENDING
