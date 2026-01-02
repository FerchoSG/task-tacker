"""Unit tests configuration and fixtures."""

import pytest
from pathlib import Path
import tempfile

from task_tracker import TaskRepository, TaskService, ReportFormatter
from rich.console import Console


@pytest.fixture
def temp_db():
    """Create a temporary database for testing."""
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)
    yield db_path
    if db_path.exists():
        db_path.unlink()


@pytest.fixture
def repository(temp_db):
    """Create a TaskRepository instance with temporary database."""
    return TaskRepository(temp_db)


@pytest.fixture
def service(repository):
    """Create a TaskService instance."""
    return TaskService(repository)


@pytest.fixture
def console():
    """Create a Rich Console instance."""
    return Console()


@pytest.fixture
def formatter(console):
    """Create a ReportFormatter instance."""
    return ReportFormatter(console)
