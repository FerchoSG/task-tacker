"""Unit tests for Task model."""

from datetime import date
import pytest

from task_tracker.models import Task, TaskStatus


def test_task_creation():
    """Test creating a Task instance."""
    task = Task(
        id=1,
        content="Test task",
        status=TaskStatus.PENDING,
        created_date=date(2026, 1, 1)
    )
    
    assert task.id == 1
    assert task.content == "Test task"
    assert task.status == TaskStatus.PENDING
    assert task.created_date == date(2026, 1, 1)
    assert task.completed_date is None


def test_task_is_backlog():
    """Test Task.is_backlog method."""
    task = Task(
        id=1,
        content="Old task",
        status=TaskStatus.PENDING,
        created_date=date(2026, 1, 1)
    )
    
    assert task.is_backlog(date(2026, 1, 5)) is True
    assert task.is_backlog(date(2026, 1, 1)) is False
    assert task.is_backlog(date(2025, 12, 31)) is False


def test_task_is_completed():
    """Test Task.is_completed method."""
    pending_task = Task(
        id=1,
        content="Pending",
        status=TaskStatus.PENDING,
        created_date=date(2026, 1, 1)
    )
    
    completed_task = Task(
        id=2,
        content="Done",
        status=TaskStatus.DONE,
        created_date=date(2026, 1, 1),
        completed_date=date(2026, 1, 2)
    )
    
    assert pending_task.is_completed() is False
    assert completed_task.is_completed() is True


def test_task_is_pending():
    """Test Task.is_pending method."""
    pending_task = Task(
        id=1,
        content="Pending",
        status=TaskStatus.PENDING,
        created_date=date(2026, 1, 1)
    )
    
    completed_task = Task(
        id=2,
        content="Done",
        status=TaskStatus.DONE,
        created_date=date(2026, 1, 1),
        completed_date=date(2026, 1, 2)
    )
    
    assert pending_task.is_pending() is True
    assert completed_task.is_pending() is False


def test_task_from_db_row():
    """Test Task.from_db_row class method."""
    row = (1, "Test task", "PENDING", "2026-01-01", None)
    task = Task.from_db_row(row)
    
    assert task.id == 1
    assert task.content == "Test task"
    assert task.status == TaskStatus.PENDING
    assert task.created_date == date(2026, 1, 1)
    assert task.completed_date is None
    
    # Test with completed date
    row_with_completion = (2, "Done task", "DONE", "2026-01-01", "2026-01-02")
    completed_task = Task.from_db_row(row_with_completion)
    
    assert completed_task.completed_date == date(2026, 1, 2)
