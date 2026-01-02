"""Task repository implementation."""

import sqlite3
from datetime import date
from pathlib import Path
from typing import List

from ..config import settings
from ..exceptions import DatabaseConnectionError, TaskNotFoundException
from ..models import Task, TaskStatus


class TaskRepository:
    """Repository class to handle all database operations for tasks."""

    def __init__(self, db_path: Path = None):
        """
        Initialize the repository.
        
        Args:
            db_path: Optional custom database path
        """
        self.db_path = db_path or settings.get_db_path()
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        """
        Create and return a database connection.
        
        Raises:
            DatabaseConnectionError: If connection fails
        """
        try:
            return sqlite3.connect(self.db_path)
        except sqlite3.Error as e:
            raise DatabaseConnectionError(f"Failed to connect to database: {e}")

    def _init_db(self) -> None:
        """Initialize the database and create the tasks table if it doesn't exist."""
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
        """
        Add a new task to the database.
        
        Args:
            content: The task description
            created_date: Task creation date
            
        Returns:
            The ID of the newly created task
        """
        with self._get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO tasks (content, status, created_date, completed_date) VALUES (?, ?, ?, ?)",
                (content, TaskStatus.PENDING.value, created_date.isoformat(), None)
            )
            return cursor.lastrowid

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by its ID.
        
        Args:
            task_id: The task ID
            
        Returns:
            Task instance
            
        Raises:
            TaskNotFoundException: If task is not found
        """
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks WHERE id = ?",
                (task_id,)
            ).fetchone()
            
            if row is None:
                raise TaskNotFoundException(task_id)
            
            return Task.from_db_row(row)

    def mark_task_done(self, task_id: int, completed_date: date) -> None:
        """
        Mark a task as completed.
        
        Args:
            task_id: The ID of the task to complete
            completed_date: Completion date
            
        Raises:
            TaskNotFoundException: If task is not found
        """
        with self._get_connection() as conn:
            # Check if task exists
            result = conn.execute("SELECT id FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if result is None:
                raise TaskNotFoundException(task_id)
            
            # Update task
            conn.execute(
                "UPDATE tasks SET status = ?, completed_date = ? WHERE id = ?",
                (TaskStatus.DONE.value, completed_date.isoformat(), task_id)
            )

    def get_completed_tasks_by_date(self, completed_date: date) -> List[Task]:
        """
        Get all tasks completed on a specific date.
        
        Args:
            completed_date: Date to filter by
            
        Returns:
            List of completed tasks
        """
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks "
                "WHERE status = ? AND completed_date = ? ORDER BY id ASC",
                (TaskStatus.DONE.value, completed_date.isoformat())
            ).fetchall()
            return [Task.from_db_row(row) for row in rows]

    def get_pending_tasks(self) -> List[Task]:
        """
        Get all pending tasks ordered by creation date.
        
        Returns:
            List of pending tasks
        """
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT id, content, status, created_date, completed_date FROM tasks "
                "WHERE status = ? ORDER BY created_date ASC, id ASC",
                (TaskStatus.PENDING.value,)
            ).fetchall()
            return [Task.from_db_row(row) for row in rows]
    
    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by ID.
        
        Args:
            task_id: The task ID
            
        Raises:
            TaskNotFoundException: If task is not found
        """
        with self._get_connection() as conn:
            result = conn.execute("SELECT id FROM tasks WHERE id = ?", (task_id,)).fetchone()
            if result is None:
                raise TaskNotFoundException(task_id)
            
            conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
