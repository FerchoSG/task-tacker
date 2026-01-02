import sqlite3
from datetime import date
from pathlib import Path
from typing import List

from ..config import settings
from ..exceptions import DatabaseConnectionError, TaskNotFoundException
from ..models import Task, TaskStatus


class TaskRepository:

    def __init__(self, db_path: Path = None):
        self.db_path = db_path or settings.get_db_path()
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        try:
            return sqlite3.connect(self.db_path)
        except sqlite3.Error as e:
            raise DatabaseConnectionError(f"Failed to connect to database: {e}")

    def _init_db(self) -> None:
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_date TEXT NOT NULL,
                    completed_date TEXT
                )
            """)

    def add_task(self, content: str, created_date: date) -> int:
        with self._get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (content, status, created_date, completed_date) VALUES (?, ?, ?, ?)",
                (content, TaskStatus.PENDING.value, created_date.isoformat(), None)
            )
            return cursor.lastrowid

    def get_task_by_id(self, task_id: int) -> Task:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks WHERE id = ?",
                (task_id,)
            ).fetchone()
            if row is None:
                raise TaskNotFoundException(task_id)
            return Task.from_db_row(row)

    def mark_task_done(self, task_id: int, completed_date: date) -> None:
        with self._get_connection() as conn:
            result = conn.execute("SELECT id FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if result is None:
                raise TaskNotFoundException(task_id)
            conn.execute(
                "UPDATE tasks SET status = ?, completed_date = ? WHERE id = ?",
                (TaskStatus.DONE.value, completed_date.isoformat(), task_id)
            )

    def get_completed_tasks_by_date(self, completed_date: date) -> List[Task]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks "
                "WHERE status = ? AND completed_date = ? ORDER BY id ASC",
                (TaskStatus.DONE.value, completed_date.isoformat())
            ).fetchall()
            return [Task.from_db_row(row) for row in rows]

    def get_pending_tasks(self) -> List[Task]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks "
                "WHERE status = ? ORDER BY created_date ASC, id ASC",
                (TaskStatus.PENDING.value,)
            ).fetchall()
            return [Task.from_db_row(row) for row in rows]
    
    def get_all_completed_tasks(self) -> List[Task]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks "
                "WHERE status = ? ORDER BY completed_date DESC, id DESC",
                (TaskStatus.DONE.value,)
            ).fetchall()
            return [Task.from_db_row(row) for row in rows]
    
    def get_last_working_date(self) -> date | None:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT completed_date FROM tasks "
                "WHERE status = ? AND completed_date IS NOT NULL "
                "ORDER BY completed_date DESC LIMIT 1",
                (TaskStatus.DONE.value,)
            ).fetchone()
            if row and row[0]:
                return date.fromisoformat(row[0])
            return None
    
    def delete_task(self, task_id: int) -> None:
        with self._get_connection() as conn:
            result = conn.execute("SELECT id FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if result is None:
                raise TaskNotFoundException(task_id)
            conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
