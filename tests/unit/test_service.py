"""Unit tests for TaskService."""

from datetime import date
import pytest

from task_tracker.exceptions import EmptyTaskContentError, TaskNotFoundException
from task_tracker.models import TaskStatus


def test_add_task(service):
    """Test adding a new task."""
    task_id = service.add_task("Test task")
    assert task_id == 1
    
    task = service.get_task(task_id)
    assert task.content == "Test task"
    assert task.status == TaskStatus.PENDING


def test_add_empty_task(service):
    """Test adding an empty task raises exception."""
    with pytest.raises(EmptyTaskContentError):
        service.add_task("")
    
    with pytest.raises(EmptyTaskContentError):
        service.add_task("   ")


def test_complete_task(service):
    """Test completing a task."""
    task_id = service.add_task("Task to complete")
    completed_task = service.complete_task(task_id)
    
    assert completed_task.status == TaskStatus.DONE
    assert completed_task.completed_date == date.today()


def test_complete_nonexistent_task(service):
    """Test completing a task that doesn't exist."""
    with pytest.raises(TaskNotFoundException):
        service.complete_task(999)


def test_get_all_pending_tasks(service):
    """Test getting all pending tasks."""
    service.add_task("Task 1")
    service.add_task("Task 2")
    task_id_3 = service.add_task("Task 3")
    
    service.complete_task(task_id_3)
    
    pending = service.get_all_pending_tasks()
    assert len(pending) == 2
    assert all(task.is_pending() for task in pending)


def test_generate_standup_report(service):
    """Test generating a standup report."""
    service.add_task("Task 1")
    service.add_task("Task 2")
    
    report = service.generate_standup_report()
    
    assert report.report_date == date.today()
    assert len(report.pending_tasks) == 2
    assert len(report.completed_tasks) == 0
