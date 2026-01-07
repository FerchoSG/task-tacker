from datetime import date, timedelta
from typing import List, Optional

from ..exceptions import EmptyTaskContentError
from ..models import StandupReport, Task
from ..repositories import TaskRepository


class TaskService:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def add_task(self, content: str, created_date: Optional[date] = None) -> int:
        if not content or not content.strip():
            raise EmptyTaskContentError()
        task_date = created_date if created_date else date.today()
        return self.repository.add_task(content.strip(), task_date)

    def complete_task(self, task_id: int, completed_date: Optional[date] = None) -> Task:
        completion_date = completed_date if completed_date else date.today()
        self.repository.mark_task_done(task_id, completion_date)
        return self.repository.get_task_by_id(task_id)

    def generate_standup_report(self) -> StandupReport:
        today = date.today()
        last_working_date = self._get_last_working_date(today)
        completed_tasks = self.repository.get_completed_tasks_by_date(last_working_date)
        pending_tasks = self.repository.get_pending_tasks()
        return StandupReport(
            report_date=today,
            yesterday_date=last_working_date,
            completed_tasks=completed_tasks,
            pending_tasks=pending_tasks
        )

    def get_all_pending_tasks(self) -> List[Task]:
        return self.repository.get_pending_tasks()
    
    def get_all_completed_tasks(self) -> List[Task]:
        return self.repository.get_all_completed_tasks()
    
    def get_task(self, task_id: int) -> Task:
        return self.repository.get_task_by_id(task_id)
    
    def delete_task(self, task_id: int) -> None:
        self.repository.delete_task(task_id)

    def update_task(self, task_id: int, new_content: str) -> Task:
        if not new_content or not new_content.strip():
            raise EmptyTaskContentError()
        self.repository.update_task_content(task_id, new_content.strip())
        return self.repository.get_task_by_id(task_id)

    def search_tasks(self, keyword: str) -> List[Task]:
        return self.repository.search_tasks(keyword)

    @staticmethod
    def _get_previous_day(current_date: date) -> date:
        return current_date - timedelta(days=1)
    
    def _get_last_working_date(self, current_date: date) -> date:
        last_date = self.repository.get_last_working_date()
        if last_date is None:
            return self._get_previous_day(current_date)
        return last_date
