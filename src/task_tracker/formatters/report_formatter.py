from datetime import date
from typing import List, Dict
import os

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from ..config import settings
from ..models import StandupReport, Task


class ReportFormatter:

    DARK_THEME = {
        'primary': '#00d4ff',
        'success': '#00ff9f', 
        'error': '#ff006e',
        'warning': '#ffbe0b',
        'muted': '#6c757d',
        'text': '#f8f9fa',
        'border': '#495057'
    }
    
    LIGHT_THEME = {
        'primary': '#0066cc',
        'success': '#28a745',
        'error': '#dc3545',
        'warning': '#fd7e14',
        'muted': '#6c757d',
        'text': '#212529',
        'border': '#dee2e6'
    }

    def __init__(self, console: Console = None):
        self.console = console or Console()
        self.width = settings.REPORT_WIDTH
        self.colors = self._get_theme_colors()
    
    def _get_theme_colors(self) -> Dict[str, str]:
        theme = settings.load_theme()
        
        if theme == 'auto':
            # Detectar tema del terminal
            term_program = os.getenv('TERM_PROGRAM', '').lower()
            colorfgbg = os.getenv('COLORFGBG', '')
            
            # Heurística para detectar fondo claro
            if 'light' in colorfgbg or colorfgbg.endswith('15'):
                return self.LIGHT_THEME
            elif term_program == 'apple_terminal':
                # Terminal de macOS típicamente usa fondo blanco por defecto
                return self.LIGHT_THEME
            else:
                return self.DARK_THEME
        elif theme == 'light':
            return self.LIGHT_THEME
        else:
            return self.DARK_THEME

    def print_success(self, message: str) -> None:
        text = Text()
        text.append("✓ ", style=f"bold {self.colors['success']}")
        text.append(message, style=self.colors['text'])
        self.console.print(text)

    def print_error(self, message: str) -> None:
        text = Text()
        text.append("✗ ", style=f"bold {self.colors['error']}")
        text.append(message, style=self.colors['error'])
        self.console.print(text)
    
    def print_info(self, message: str) -> None:
        text = Text()
        text.append("ⓘ ", style=self.colors['primary'])
        text.append(message, style=self.colors['muted'])
        self.console.print(text)

    def print_standup_report(self, report: StandupReport) -> None:
        self.console.print()
        title = Text()
        title.append("📊 Daily Standup ", style=f"bold {self.colors['primary']}")
        title.append(f"• {report.report_date.strftime('%b %d, %Y')}", style=self.colors['muted'])
        
        panel = Panel(
            self._build_standup_content(report),
            title=title,
            border_style=self.colors['border'],
            padding=(1, 2)
        )
        self.console.print(panel)
        self.console.print()

    def _build_standup_content(self, report: StandupReport) -> Text:
        content = Text()
        today = date.today()
        days_diff = (today - report.yesterday_date).days
        
        if days_diff == 1:
            date_str = report.yesterday_date.strftime('%b %d')
        else:
            date_str = f"{report.yesterday_date.strftime('%b %d')} ({days_diff}d ago)"
        
        content.append(f"Yesterday ", style=f"bold {self.colors['success']}")
        content.append(f"{date_str}\n", style=self.colors['muted'])
        
        if report.completed_tasks:
            for task in report.completed_tasks:
                content.append(f"  ✓ {task.content}\n", style=self.colors['text'])
        else:
            content.append("  No tasks completed\n", style=f"italic {self.colors['muted']}")
        
        content.append("\n")
        content.append(f"Today\n", style=f"bold {self.colors['primary']}")
        
        if report.pending_tasks:
            for task in report.pending_tasks:
                if task.is_backlog(today):
                    content.append(f"  ! {task.content} ", style=self.colors['error'])
                    content.append("overdue\n", style=f"italic {self.colors['error']}")
                else:
                    content.append(f"  • {task.content}\n", style=self.colors['text'])
        else:
            content.append("  No pending tasks", style=f"italic {self.colors['muted']}")
        
        return content

    def print_pending_tasks_list(self, tasks: List[Task]) -> None:
        if not tasks:
            self.console.print()
            text = Text("No pending tasks", style=f"italic {self.colors['muted']}")
            self.console.print(Panel(text, border_style=self.colors['border']))
            self.console.print()
            return
        
        table = Table(
            show_header=True,
            header_style=f"bold {self.colors['primary']}",
            border_style=self.colors['border'],
            title="📋 Pending Tasks",
            title_style=f"bold {self.colors['primary']}"
        )
        
        table.add_column("ID", justify="right", style=self.colors['warning'], width=4)
        table.add_column("Task", style=self.colors['text'])
        table.add_column("Created", justify="right", style=self.colors['muted'], width=12)
        
        for task in tasks:
            table.add_row(
                str(task.id),
                task.content,
                task.created_date.strftime('%b %d, %Y')
            )
        
        self.console.print()
        self.console.print(table)
        self.console.print()

    def print_completed_tasks_list(self, tasks: List[Task]) -> None:
        if not tasks:
            self.console.print()
            text = Text("No completed tasks", style=f"italic {self.colors['muted']}")
            self.console.print(Panel(text, border_style=self.colors['border']))
            self.console.print()
            return
        
        table = Table(
            show_header=True,
            header_style=f"bold {self.colors['success']}",
            border_style=self.colors['border'],
            title="✓ Completed Tasks",
            title_style=f"bold {self.colors['success']}"
        )
        
        table.add_column("ID", justify="right", style=self.colors['success'], width=4)
        table.add_column("Task", style=self.colors['text'])
        table.add_column("Completed", justify="right", style=self.colors['muted'], width=12)
        
        for task in tasks:
            completed_date = task.completed_date.strftime('%b %d, %Y') if task.completed_date else "N/A"
            table.add_row(
                str(task.id),
                task.content,
                completed_date
            )
        
        self.console.print()
        self.console.print(table)
        self.console.print()
