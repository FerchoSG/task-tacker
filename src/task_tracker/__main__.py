import logging
import sys
from datetime import date, timedelta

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
    help="Daily Standup Task Manager",
    add_completion=False
)

console = Console()
repository = TaskRepository()
service = TaskService(repository)
formatter = ReportFormatter(console)


@app.command()
def add(
    content: str = typer.Argument(..., help="Task description"),
    yesterday: bool = typer.Option(False, "--yesterday", "-y", help="Add task for yesterday")
):
    """Add a new task. Use --yesterday to add a task from the previous day."""
    try:
        task_date = date.today() - timedelta(days=1) if yesterday else None
        task_id = service.add_task(content, task_date)
        date_info = " (yesterday)" if yesterday else ""
        formatter.print_success(f"Task added with ID: {task_id}{date_info}")
    except EmptyTaskContentError:
        formatter.print_error("Task content cannot be empty")
        raise typer.Exit(code=1)
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def done(
    task_id: int = typer.Argument(..., help="Task ID to mark as completed"),
    yesterday: bool = typer.Option(False, "--yesterday", "-y", help="Mark as completed yesterday")
):
    """Mark a task as completed. Use --yesterday to mark it as completed on the previous day."""
    try:
        completion_date = date.today() - timedelta(days=1) if yesterday else None
        service.complete_task(task_id, completion_date)
        date_info = " (yesterday)" if yesterday else ""
        formatter.print_success(f"Task {task_id} marked as completed{date_info}")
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
        if not keyword or not keyword.strip():
            formatter.print_error("Search keyword cannot be empty")
            raise typer.Exit(code=1)
        
        tasks = service.search_tasks(keyword)
        if not tasks:
            formatter.print_info(f"No tasks found matching '{keyword}'")
            return
        
        from rich.table import Table
        table = Table(
            show_header=True,
            header_style=f"bold {formatter.colors['primary']}",
            border_style=formatter.colors['border'],
            title=f"🔍 Search: '{keyword}'",
            title_style=f"bold {formatter.colors['primary']}"
        )
        
        table.add_column("", justify="center", width=2)
        table.add_column("ID", justify="right", width=4)
        table.add_column("Task", style=formatter.colors['text'])
        table.add_column("Status", justify="center", width=10)
        table.add_column("Date", justify="right", style=formatter.colors['muted'], width=12)
        
        for task in tasks:
            status_icon = "✓" if task.is_completed() else "•"
            icon_color = formatter.colors['success'] if task.is_completed() else formatter.colors['primary']
            status = f"[{formatter.colors['success']}]Done[/{formatter.colors['success']}]" if task.is_completed() else f"[{formatter.colors['primary']}]Pending[/{formatter.colors['primary']}]"
            
            table.add_row(
                f"[{icon_color}]{status_icon}[/{icon_color}]",
                f"[{icon_color}]{task.id}[/{icon_color}]",
                task.content,
                status,
                task.created_date.strftime('%b %d, %Y')
            )
        
        console.print()
        console.print(table)
        console.print()
    except DatabaseConnectionError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


@app.command()
def version():
    from task_tracker import __version__
    formatter.print_info(f"Task Tracker v{__version__}")


@app.command()
def theme(mode: str = typer.Argument(..., help="Theme mode: 'dark', 'light', or 'auto'")):
    """Set the color theme for the terminal output."""
    from task_tracker.config import settings
    try:
        if mode not in ['dark', 'light', 'auto']:
            formatter.print_error("Theme must be 'dark', 'light', or 'auto'")
            raise typer.Exit(code=1)
        
        settings.save_theme(mode)
        
        # Actualizar el formatter con los nuevos colores
        formatter.colors = formatter._get_theme_colors()
        
        formatter.print_success(f"Theme set to '{mode}'")
        
        if mode == 'auto':
            current_theme = 'light' if formatter.colors == formatter.LIGHT_THEME else 'dark'
            formatter.print_info(f"Auto-detected theme: {current_theme}")
            
    except ValueError as e:
        formatter.print_error(str(e))
        raise typer.Exit(code=1)


def main():
    app()


if __name__ == "__main__":
    main()
