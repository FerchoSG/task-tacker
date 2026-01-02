import logging
import sys

import typer
from rich.console import Console

from task_tracker import TaskRepository, TaskService, ReportFormatter
from task_tracker.exceptions import (
    TaskNotFoundException,
    EmptyTaskContentError,
    DatabaseConnectionError
)

logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/tmp/task_tracker.log'),
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger(__name__)

app = typer.Typer(
    name="task_tracker",
    help="Daily Standup Task Manager - Retro Edition 🎮",
    add_completion=False
)

console = Console()
repository = TaskRepository()
service = TaskService(repository)
formatter = ReportFormatter(console)


@app.command()
def add(content: str = typer.Argument(..., help="Task description")):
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
    try:
        service.complete_task(task_id)
        formatter.print_success(f"Task {task_id} marked as completed")
    except TaskNotFoundException:
        formatter.print_error(f"Task {task_id} not found")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def standup():
    try:
        report = service.generate_standup_report()
        formatter.print_standup_report(report)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def list():
    try:
        tasks = service.get_all_pending_tasks()
        formatter.print_pending_tasks_list(tasks)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def completed():
    try:
        tasks = service.get_all_completed_tasks()
        formatter.print_completed_tasks_list(tasks)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def delete(task_id: int = typer.Argument(..., help="Task ID to delete")):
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
def edit(task_id: int = typer.Argument(..., help="Task ID to edit"),
         content: str = typer.Argument(..., help="New task content")):
    try:
        task = service.update_task(task_id, content)
        formatter.print_success(f"Task {task_id} updated successfully")
    except TaskNotFoundException:
        formatter.print_error(f"Task {task_id} not found")
        raise typer.Exit(code=1)
    except EmptyTaskContentError:
        formatter.print_error("Task content cannot be empty")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def search(keyword: str = typer.Argument(..., help="Keyword to search for")):
    try:
        tasks = service.search_tasks(keyword)
        if not tasks:
            formatter.print_info(f"No tasks found matching '{keyword}'")
            return
        console.print(f"\n[rgb(56,102,65)]Search Results for '{keyword}'[/rgb(56,102,65)]")
        console.print("[rgb(167,201,87)]" + "─" * 40 + "[/rgb(167,201,87)]")
        for task in tasks:
            status_icon = "✓" if task.is_completed() else "·"
            status_color = "rgb(106,153,78)" if task.is_completed() else "rgb(188,71,73)"
            console.print(f"[{status_color}]{status_icon}[/{status_color}] [{status_color}]{task.id:2d}[/{status_color}] {task.content} [dim rgb(242,232,207)]{task.created_date.isoformat()}[/dim rgb(242,232,207)]")
        console.print()
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def version():
    from task_tracker import __version__
    formatter.print_info(f"Task Tracker v{__version__}")


def main():
    app()


if __name__ == "__main__":
    main()
