from datetime import date
from typing import List

from rich.console import Console

from ..config import settings
from ..models import StandupReport, Task


class ReportFormatter:

    def __init__(self, console: Console = None):
        self.console = console or Console()
        self.width = settings.REPORT_WIDTH

    def print_success(self, message: str) -> None:
        self.console.print(f"[rgb(106,153,78)]✓[/rgb(106,153,78)] {message}")

    def print_error(self, message: str) -> None:
        self.console.print(f"[rgb(188,71,73)]✗[/rgb(188,71,73)] {message}")
    
    def print_info(self, message: str) -> None:
        self.console.print(f"[dim rgb(242,232,207)]→[/dim rgb(242,232,207)] {message}")

    def print_standup_report(self, report: StandupReport) -> None:
        self._print_header(report.report_date)
        self._print_yesterday_section(report.yesterday_date, report.completed_tasks)
        self._print_today_section(report.report_date, report.pending_tasks)
        self._print_footer()

    def print_pending_tasks_list(self, tasks: List[Task]) -> None:
        if not tasks:
            self.console.print("\n[dim rgb(242,232,207)]No pending tasks[/dim rgb(242,232,207)]\n")
            return
        self.console.print("\n[rgb(56,102,65)]Pending Tasks[/rgb(56,102,65)]")
        self.console.print("[rgb(167,201,87)]" + "─" * 40 + "[/rgb(167,201,87)]")
        for task in tasks:
            self.console.print(f"[rgb(188,71,73)]{task.id:2d}[/rgb(188,71,73)] {task.content} [dim rgb(242,232,207)]{task.created_date.isoformat()}[/dim rgb(242,232,207)]")
        self.console.print()

    def print_completed_tasks_list(self, tasks: List[Task]) -> None:
        if not tasks:
            self.console.print("\n[dim rgb(242,232,207)]No completed tasks[/dim rgb(242,232,207)]\n")
            return
        self.console.print("\n[rgb(56,102,65)]Completed Tasks[/rgb(56,102,65)]")
        self.console.print("[rgb(167,201,87)]" + "─" * 40 + "[/rgb(167,201,87)]")
        for task in tasks:
            completed_date = task.completed_date.isoformat() if task.completed_date else "N/A"
            self.console.print(f"[rgb(106,153,78)]{task.id:2d}[/rgb(106,153,78)] {task.content} [dim rgb(242,232,207)]{completed_date}[/dim rgb(242,232,207)]")
        self.console.print()

    def _print_header(self, report_date: date) -> None:
        self.console.print(f"\n[bold rgb(56,102,65)]Daily Standup[/bold rgb(56,102,65)] [dim rgb(242,232,207)]{report_date.strftime(settings.DISPLAY_DATE_FORMAT)}[/dim rgb(242,232,207)]")
        self.console.print("[rgb(167,201,87)]" + "─" * 40 + "[/rgb(167,201,87)]\n")

    def _print_yesterday_section(self, yesterday: date, tasks: List[Task]) -> None:
        today = date.today()
        days_diff = (today - yesterday).days
        if days_diff == 1:
            date_label = f"[dim rgb(242,232,207)]{yesterday.isoformat()}[/dim rgb(242,232,207)]"
        elif days_diff > 1:
            date_label = f"[dim rgb(242,232,207)]{yesterday.isoformat()} ({days_diff} days ago)[/dim rgb(242,232,207)]"
        else:
            date_label = f"[dim rgb(242,232,207)]{yesterday.isoformat()}[/dim rgb(242,232,207)]"
        self.console.print(f"[rgb(56,102,65)]Last Working Day[/rgb(56,102,65)] {date_label}")
        if tasks:
            for task in tasks:
                self.console.print(f"  [rgb(106,153,78)]✓[/rgb(106,153,78)] {task.content}")
        else:
            self.console.print("  [dim rgb(242,232,207)]No tasks completed[/dim rgb(242,232,207)]")
        self.console.print()

    def _print_today_section(self, today: date, tasks: List[Task]) -> None:
        self.console.print("[rgb(56,102,65)]Today[/rgb(56,102,65)]")
        if tasks:
            for task in tasks:
                if task.is_backlog(today):
                    self.console.print(f"  [rgb(188,71,73)]![/rgb(188,71,73)] {task.content} [dim rgb(188,71,73)]overdue[/dim rgb(188,71,73)]")
                else:
                    self.console.print(f"  [rgb(167,201,87)]·[/rgb(167,201,87)] {task.content}")
        else:
            self.console.print("  [dim rgb(242,232,207)]No pending tasks[/dim rgb(242,232,207)]")
        self.console.print()

    def _print_footer(self) -> None:
        self.console.print("[rgb(167,201,87)]" + "─" * 40 + "[/rgb(167,201,87)]")
