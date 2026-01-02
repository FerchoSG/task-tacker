# 📋 Daily Standup Task Manager 🎮

> A production-ready CLI application for managing daily tasks and generating standup reports with a retro terminal aesthetic.

![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## ✨ Features

- 🎯 **Task Management** - Add, complete, delete, and list tasks
- 📊 **Daily Standup Reports** - Generate beautiful standup reports
- ⚡ **Backlog Tracking** - Automatic identification of overdue tasks
- 🎨 **Retro UI** - Beautiful ASCII art terminal interface
- 🏗️ **Clean Architecture** - Scalable and maintainable codebase
- 🧪 **Fully Tested** - Comprehensive test suite included
- 🔒 **Type Safe** - Full type hints with mypy support

## 📸 Screenshots

```
+----------------------------------------------------------+
|          * * * DAILY STANDUP TASK MANAGER * * *          |
|                  >> January 01, 2026 <<                  |
+----------------------------------------------------------+

+- [YESTERDAY'S ACHIEVEMENTS] ---------------------------+
|  Status: DONE | Date: 2025-12-31                        |
+----------------------------------------------------------+

    #ID  TASK DESCRIPTION
      1  Implemented authentication
      2  Fixed critical bugs

+- [TODAY'S PLAN] ----------------------------------------+
|  Status: PENDING | Includes BACKLOG items              |
+----------------------------------------------------------+

    #ID  TASK DESCRIPTION                         DATE
      3  !!! Review pull requests [BACKLOG]    2025-12-30
      4  >>> Write documentation                2026-01-01
```

## 🏗️ Architecture

This project follows **Clean Architecture** and **SOLID** principles:

```
task_tracker/
├── src/task_tracker/           # Source code
│   ├── __init__.py            # Package exports
│   ├── __main__.py            # CLI entry point
│   ├── models/                # 📦 Domain Models
│   │   ├── task.py           #    - Task entity
│   │   └── report.py         #    - Report entity
│   ├── repositories/          # 💾 Data Access Layer
│   │   └── __init__.py       #    - Database operations
│   ├── services/              # 🎯 Business Logic
│   │   └── task_service.py   #    - Task operations
│   ├── formatters/            # 🎨 Presentation Layer
│   │   └── report_formatter.py #  - Console output
│   ├── config/                # ⚙️ Configuration
│   │   └── __init__.py       #    - Settings management
│   └── exceptions/            # ⚠️ Custom Exceptions
│       └── __init__.py       #    - Error handling
├── tests/                     # 🧪 Test Suite
│   ├── unit/                 #    - Unit tests
│   ├── integration/          #    - Integration tests
│   └── conftest.py          #    - Pytest fixtures
├── .gitignore                # Git ignore rules
├── pyproject.toml            # Project metadata
├── requirements.txt          # Dependencies
├── requirements-dev.txt      # Dev dependencies
└── README.md                 # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip

### Installation

```bash
# Clone or download the repository
cd task_tracker

# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set PYTHONPATH (required for running as module)
# Windows PowerShell:
$env:PYTHONPATH = "$PWD\src"
# Linux/Mac (bash/zsh):
export PYTHONPATH="$PWD/src"
```

### Alternative: Install as Package

```bash
# Install in editable mode
pip install -e .

# Now you can use the command directly
task-tracker standup
```

## 📖 Usage

### Basic Commands

```bash
# Add a new task
python -m task_tracker add "Implement authentication feature"
# Output: [Success] Task added with ID: 1

# Mark a task as done
python -m task_tracker done 1
# Output: [Success] Task 1 marked as completed

# Generate standup report (THE MAIN FEATURE)
python -m task_tracker standup
# Shows: Yesterday's completed tasks + Today's pending tasks

# List all pending tasks
python -m task_tracker list
# Shows: All pending tasks with backlog highlighted

# Delete a task
python -m task_tracker delete 5
# Output: [Success] Task 5 deleted successfully

# Show version
python -m task_tracker version
# Output: [Info] Task Tracker v2.0.0
```

### If Installed as Package

```bash
task-tracker add "Review pull requests"
task-tracker done 1
task-tracker standup
task-tracker list
task-tracker delete 5
task-tracker version
```

### Daily Workflow Example

```bash
# Monday morning - Add your tasks
python -m task_tracker add "Review PRs from team"
python -m task_tracker add "Implement OAuth login"
python -m task_tracker add "Write unit tests"

# During the day - Complete tasks
python -m task_tracker done 1
python -m task_tracker done 3

# Tuesday morning - Generate standup
python -m task_tracker standup
# Shows:
# ✅ Yesterday: Task 1 and 3 (completed)
# 📋 Today: Task 2 (pending - highlighted as backlog)
```

## 🎯 Key Features Explained

### 🎪 Standup Report (Core Feature)

The standup report intelligently shows:

**Yesterday's Achievements** 🟢
- Tasks marked as DONE yesterday
- Helps you remember what you accomplished

**Today's Plan** 🚀
- ALL pending tasks (not just today's)
- **Backlog items** highlighted in yellow with "!!!" marker
- Shows creation date to identify old vs new tasks

### 🏷️ Backlog Tracking

Tasks are **automatically** marked as backlog if:
- Status = PENDING
- Created before today

This helps you identify tasks that need attention!

### 🎨 Retro Terminal Style

- ASCII borders and decorations
- Color-coded sections (green, cyan, yellow)
- Reverse text headers
- Vintage computing aesthetic

## 📊 Database Schema

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    status TEXT NOT NULL,  -- 'PENDING' or 'DONE'
    created_date TEXT NOT NULL,  -- ISO 8601 (YYYY-MM-DD)
    completed_date TEXT  -- ISO 8601 (nullable)
);
```

## 🧪 Testing

```bash
# Install dev dependencies first
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage report
pytest --cov=task_tracker --cov-report=html --cov-report=term

# Run specific test file
pytest tests/unit/test_models.py
pytest tests/unit/test_service.py

# View HTML coverage report
# Open: htmlcov/index.html in your browser
```

### Test Structure

```
tests/
├── conftest.py              # Shared fixtures
├── unit/
│   ├── test_models.py      # Task & Report model tests
│   └── test_service.py     # TaskService tests
└── integration/
    └── (integration tests here)
```

## 🔧 Development

### Setting Up Development Environment

```bash
# Clone and setup
cd task_tracker
python -m venv .venv
source .venv/bin/activate  # or .\.venv\Scripts\activate on Windows

# Install all dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Set PYTHONPATH
export PYTHONPATH="$PWD/src"  # Linux/Mac
$env:PYTHONPATH = "$PWD\src"  # Windows
```

### Code Quality Tools

```bash
# Format code with Black
black src/ tests/

# Type checking with mypy
mypy src/

# Linting with flake8
flake8 src/ tests/

# Run all quality checks
black src/ tests/ && mypy src/ && flake8 src/ tests/ && pytest
```

### Adding New Features

1. **Model changes**: Edit `src/task_tracker/models/`
2. **Database operations**: Edit `src/task_tracker/repositories/`
3. **Business logic**: Edit `src/task_tracker/services/`
4. **UI changes**: Edit `src/task_tracker/formatters/`
5. **New commands**: Edit `src/task_tracker/__main__.py`
6. **Add tests**: Create in `tests/unit/` or `tests/integration/`

## 📦 Building & Distribution

### Building the Package

```bash
# Install build tools
pip install build

# Build distribution packages
python -m build

# This creates:
# - dist/task_tracker-2.0.0.tar.gz
# - dist/task_tracker-2.0.0-py3-none-any.whl
```

### Installing Locally

```bash
# Install from wheel
pip install dist/task_tracker-2.0.0-py3-none-any.whl

# Now use the command directly (no PYTHONPATH needed)
task-tracker standup
```

### Publishing to PyPI (Optional)

```bash
# Install twine
pip install twine

# Upload to PyPI
twine upload dist/*
```

## 🛠️ Configuration

Edit `src/task_tracker/config/__init__.py` to customize:

```python
class Settings:
    DB_NAME: str = "tasks.db"
    APP_NAME: str = "Daily Standup Task Manager"
    REPORT_WIDTH: int = 58
    RETRO_STYLE: bool = True
```

## 🐛 Troubleshooting

### "No module named task_tracker"

**Solution**: Set PYTHONPATH or install the package

```bash
# Option 1: Set PYTHONPATH
export PYTHONPATH="$PWD/src"  # Linux/Mac
$env:PYTHONPATH = "$PWD\src"  # Windows

# Option 2: Install package
pip install -e .
```

### "Database is locked"

**Solution**: Make sure no other instance is running

```bash
# Check for running Python processes
# Close other terminal windows running the app
```

### Tests failing

**Solution**: Install dev dependencies

```bash
pip install -r requirements-dev.txt
```

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Code Style**: Follow existing architecture patterns
2. **Testing**: Add tests for new features
3. **Documentation**: Update README and docstrings
4. **Quality**: Run `black`, `mypy`, and `flake8` before committing
5. **Commits**: Write clear, descriptive commit messages

## 🎓 Learning Resources

### Design Patterns Used

This project is a great reference for learning:

- ✅ **Clean Architecture** - Separation of layers
- ✅ **Repository Pattern** - Data access abstraction
- ✅ **Service Layer Pattern** - Business logic encapsulation
- ✅ **Dependency Injection** - Loose coupling
- ✅ **SOLID Principles** - Single Responsibility, Open/Closed, etc.
- ✅ **Domain-Driven Design** - Rich domain models
- ✅ **Type Hints** - Static type checking
- ✅ **Custom Exceptions** - Better error handling

### Layer Responsibilities

| Layer | Purpose | Example |
|-------|---------|---------|
| **Models** | Domain entities | `Task`, `StandupReport` |
| **Repositories** | Database operations | `TaskRepository` |
| **Services** | Business logic | `TaskService` |
| **Formatters** | Presentation | `ReportFormatter` |
| **Config** | Settings | `Settings` class |
| **Exceptions** | Error handling | `TaskNotFoundException` |

Perfect for learning professional Python application structure! 🚀

## 📝 License

MIT License - Feel free to use and modify!

## 👨‍💻 Author

Created with ❤️ by the Task Tracker Team

## 🙏 Acknowledgments

- Built with [Typer](https://typer.tiangolo.com/) for CLI
- Styled with [Rich](https://rich.readthedocs.io/) for terminal UI
- Inspired by daily scrum meetings

---

⭐ **Star this repo if you find it useful!** ⭐
