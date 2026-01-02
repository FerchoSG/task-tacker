"""Business logic layer for task management."""

from datetime import date, timedelta
from typing import List

from ..exceptions import EmptyTaskContentError
from ..models import StandupReport, Task
from ..repositories import TaskRepository


class TaskService:
    """Service class containing business logic for task operations."""

    def __init__(self, repository: TaskRepository):
        """
        Initialize the service.
        
        Args:
            repository: TaskRepository instance
        """
        self.repository = repository

    def add_task(self, content: str) -> int:
        """
        Add a new task with today's date.
        
        Args:
            content: Task description
            
        Returns:
            ID of the created task
            
        Raises:
            EmptyTaskContentError: If content is empty
        """
        if not content or not content.strip():
            raise EmptyTaskContentError()
        
        return self.repository.add_task(content.strip(), date.today())

    def complete_task(self, task_id: int) -> Task:
        """
        Mark a task as completed with today's date.
        
        Args:
            task_id: ID of the task to complete
            
        Returns:
            The completed task
        """
        self.repository.mark_task_done(task_id, date.today())
        return self.repository.get_task_by_id(task_id)

    def generate_standup_report(self) -> StandupReport:
        """
        Generate standup report for today.
        
        Returns:
            StandupReport containing yesterday's completed and today's pending tasks
        """
        today = date.today()
        yesterday = self._get_previous_day(today)
        
        completed_tasks = self.repository.get_completed_tasks_by_date(yesterday)
        pending_tasks = self.repository.get_pending_tasks()
        
        return StandupReport(
            report_date=today,
            yesterday_date=yesterday,
            completed_tasks=completed_tasks,
            pending_tasks=pending_tasks
        )

    def get_all_pending_tasks(self) -> List[Task]:
        """
        Get all pending tasks.
        
        Returns:
            List of pending tasks
        """
        return self.repository.get_pending_tasks()
    
    def get_task(self, task_id: int) -> Task:
        """
        Get a task by ID.
        
        Args:
            task_id: Task ID
            
        Returns:
            Task instance
        """
        return self.repository.get_task_by_id(task_id)
    
    def delete_task(self, task_id: int) -> None:
        """
        Delete a task.
        
        Args:
            task_id: Task ID
        """
        self.repository.delete_task(task_id)

    @staticmethod
    def _get_previous_day(current_date: date) -> date:
        """
        Calculate the previous working day.
        
        Note: Current implementation simply returns previous day.
        Could be extended to skip weekends if needed.
        
        Args:
            current_date: Reference date
            
        Returns:
            Previous day
        """
        return current_date - timedelta(days=1)
