from datetime import date
from pathlib import Path
from typing import List, Optional

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from ..config import settings
from ..exceptions import DatabaseConnectionError, TaskNotFoundException
from ..models import Task, TaskStatus
from ..models.db_models import Base, TaskModel


class TaskRepository:

    def __init__(self, db_path: Path = None):
        self.db_path = db_path or settings.get_db_path()
        try:
            self.engine = create_engine(f"sqlite:///{self.db_path}")
            self.SessionLocal = sessionmaker(bind=self.engine)
            self._init_db()
        except Exception as e:
            raise DatabaseConnectionError(f"Failed to initialize database: {e}")

    def _init_db(self) -> None:
        Base.metadata.create_all(self.engine)

    def _to_domain(self, task_model: TaskModel) -> Task:
        return Task(
            id=task_model.id,
            content=task_model.content,
            status=TaskStatus(task_model.status.upper()),
            created_date=task_model.created_date,
            completed_date=task_model.completed_date
        )

    def add_task(self, content: str, created_date: date) -> int:
        with Session(self.engine) as session:
            task = TaskModel(
                content=content,
                status=TaskStatus.PENDING.value,
                created_date=created_date,
                completed_date=None
            )
            session.add(task)
            session.commit()
            session.refresh(task)
            return task.id

    def get_task_by_id(self, task_id: int) -> Task:
        with Session(self.engine) as session:
            task = session.get(TaskModel, task_id)
            if task is None:
                raise TaskNotFoundException(task_id)
            return self._to_domain(task)

    def mark_task_done(self, task_id: int, completed_date: date) -> None:
        with Session(self.engine) as session:
            task = session.get(TaskModel, task_id)
            if task is None:
                raise TaskNotFoundException(task_id)
            task.status = TaskStatus.DONE.value
            task.completed_date = completed_date
            session.commit()

    def get_completed_tasks_by_date(self, completed_date: date) -> List[Task]:
        with Session(self.engine) as session:
            stmt = select(TaskModel).where(
                TaskModel.status == TaskStatus.DONE.value,
                TaskModel.completed_date == completed_date
            ).order_by(TaskModel.id)
            tasks = session.scalars(stmt).all()
            return [self._to_domain(task) for task in tasks]

    def get_pending_tasks(self) -> List[Task]:
        with Session(self.engine) as session:
            stmt = select(TaskModel).where(
                TaskModel.status == TaskStatus.PENDING.value
            ).order_by(TaskModel.created_date, TaskModel.id)
            tasks = session.scalars(stmt).all()
            return [self._to_domain(task) for task in tasks]
    
    def get_all_completed_tasks(self) -> List[Task]:
        with Session(self.engine) as session:
            stmt = select(TaskModel).where(
                TaskModel.status == TaskStatus.DONE.value
            ).order_by(TaskModel.completed_date.desc(), TaskModel.id.desc())
            tasks = session.scalars(stmt).all()
            return [self._to_domain(task) for task in tasks]
    
    def get_last_working_date(self) -> Optional[date]:
        with Session(self.engine) as session:
            stmt = select(TaskModel.completed_date).where(
                TaskModel.status == TaskStatus.DONE.value,
                TaskModel.completed_date.isnot(None)
            ).order_by(TaskModel.completed_date.desc()).limit(1)
            result = session.scalar(stmt)
            return result
    
    def delete_task(self, task_id: int) -> None:
        with Session(self.engine) as session:
            task = session.get(TaskModel, task_id)
            if task is None:
                raise TaskNotFoundException(task_id)
            session.delete(task)
            session.commit()

    def update_task_content(self, task_id: int, new_content: str) -> None:
        with Session(self.engine) as session:
            task = session.get(TaskModel, task_id)
            if task is None:
                raise TaskNotFoundException(task_id)
            task.content = new_content
            session.commit()

    def search_tasks(self, keyword: str) -> List[Task]:
        with Session(self.engine) as session:
            stmt = select(TaskModel).where(
                TaskModel.content.ilike(f"%{keyword}%")
            ).order_by(TaskModel.created_date.desc())
            tasks = session.scalars(stmt).all()
            return [self._to_domain(task) for task in tasks]