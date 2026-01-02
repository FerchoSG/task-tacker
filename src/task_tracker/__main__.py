"""
CLI interface for the Daily Standup Task Manager.

Usage:
    python -m task_tracker add "Task description"
    python -m task_tracker done <task_id>
    python -m task_tracker standup
    python -m task_tracker list
"""

import sys

import typer
from rich.console import Console

from task_tracker import TaskRepository, TaskService, ReportFormatter
from task_tracker.exceptions import (
    TaskNotFoundException,
    EmptyTaskContentError,
    DatabaseConnectionError
)


# Initialize Typer app
app = typer.Typer(
    name="task_tracker",
    help="Daily Standup Task Manager - Retro Edition 🎮",
    add_completion=False
)

# Initialize components
console = Console()
repository = TaskRepository()
service = TaskService(repository)
formatter = ReportFormatter(console)


@app.command()
def add(content: str = typer.Argument(..., help="Task description")):
    """
    Add a new task to your task list.
    
    Example:
        python -m task_tracker add "Review pull requests"
    """
    try:
        task_id = service.add_task(content)
        formatter.print_success(f"Task added with ID: {task_id}")
    except EmptyTaskContentError:
        formatter.print_error("Task content cannot be empty")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def done(task_id: int = typer.Argument(..., help="Task ID to mark as completed")):
    """
    Mark a task as completed.
    
    Example:
        python -m task_tracker done 5
    """
    try:
        task = service.complete_task(task_id)
        formatter.print_success(f"Task {task_id} marked as completed")
    except TaskNotFoundException:
        formatter.print_error(f"Task {task_id} not found")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def standup():
    """
    Generate your Daily Standup report.
    
    Shows:
    - Yesterday's completed tasks
    - Today's planned tasks (including backlog)
    """
    try:
        report = service.generate_standup_report()
        formatter.print_standup_report(report)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def list():
    """
    List all pending tasks regardless of date.
    
    This shows your complete backlog.
    """
    try:
        tasks = service.get_all_pending_tasks()
        formatter.print_pending_tasks_list(tasks)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def delete(task_id: int = typer.Argument(..., help="Task ID to delete")):
    """
    Delete a task.
    
    Example:
        python -m task_tracker delete 5
    """
    try:
        service.delete_task(task_id)
        formatter.print_success(f"Task {task_id} deleted successfully")
    except TaskNotFoundException:
        formatter.print_error(f"Task {task_id} not found")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def version():
    """Show the application version."""
    from task_tracker import __version__
    formatter.print_info(f"Task Tracker v{__version__}")


def main():
    """Entry point for the CLI application."""
    app()


if __name__ == "__main__":
    main()
