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
    help="Daily Standup Task Manager",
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
            header_style="bold #00d4ff",
            border_style="#495057",
            title=f"🔍 Search: '{keyword}'",
            title_style="bold #00d4ff"
        )
        
        table.add_column("", justify="center", width=2)
        table.add_column("ID", justify="right", width=4)
        table.add_column("Task", style="#f8f9fa")
        table.add_column("Status", justify="center", width=10)
        table.add_column("Date", justify="right", style="#6c757d", width=12)
        
        for task in tasks:
            status_icon = "✓" if task.is_completed() else "•"
            icon_color = "#00ff9f" if task.is_completed() else "#00d4ff"
            status = "[#00ff9f]Done[/#00ff9f]" if task.is_completed() else "[#00d4ff]Pending[/#00d4ff]"
            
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


def main():
    app()


if __name__ == "__main__":
    main()
