# 📋 Daily Standup Task Manager

> A production-ready CLI application for managing daily tasks and generating standup reports with modern terminal styling.

![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## ✨ Features

- 🎯 **Task Management** - Add, complete, delete, edit, and search tasks
- 📊 **Daily Standup Reports** - Generate beautiful standup reports with last working day logic
- ⚡ **Backlog Tracking** - Automatic identification of overdue tasks
- 🎨 **Modern UI** - Beautiful Rich library styling with tables and panels
- 🔍 **Search** - Find tasks by keyword across all tasks
- ✏️ **Edit** - Update task content without deleting
- 🏗️ **Clean Architecture** - Scalable and maintainable codebase with SQLAlchemy ORM
- 🧪 **Fully Tested** - Comprehensive test suite included
- 🔒 **Type Safe** - Full type hints with mypy support
- 🌍 **Global Installation** - Use `tt` command from anywhere

## 📸 Example Output

### Task List
```
                     📋 Pending Tasks                     
┏━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃   ID ┃ Task                           ┃      Created ┃
┡━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│    3 │ Write documentation            │ Jan 02, 2026 │
│    5 │ Review pull requests           │ Jan 01, 2026 │
└──────┴────────────────────────────────┴──────────────┘
```

### Standup Report
```
╭──────────── 📊 Daily Standup • Jan 02, 2026 ────────────╮
│                                                          │
│  Yesterday Jan 01 (1d ago)                               │
│    ✓ Implement authentication                            │
│    ✓ Fix critical bug                                    │
│                                                          │
│  Today                                                   │
│    • Write documentation                                 │
│    • Review pull requests                                │
│    ! Deploy to production overdue                        │
│                                                          │
╰──────────────────────────────────────────────────────────╯
```

### Search Results
```
                  🔍 Search: 'auth'                  
┏━━━━┳━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃    ┃   ID ┃ Task             ┃  Status ┃         Date ┃
┡━━━━╇━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ ✓  │    1 │ Implement auth   │   Done  │ Jan 02, 2026 │
│ •  │    3 │ Add auth feature │ Pending │ Jan 02, 2026 │
└────┴──────┴──────────────────┴─────────┴──────────────┘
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
- [uv](https://docs.astral.sh/uv/) package manager (recommended) or pip

## � Installation

### Global Installation (Recommended)

```bash
# Install globally using uv
cd task_tracker
uv tool install .

# Now use 'tt' from anywhere
tt add "My first task"
```

### Development Installation

```bash
# Clone the repository
cd task_tracker

# Sync dependencies
uv sync

# Use from virtual environment
.venv/bin/tt list
```

## 📖 Usage

All commands are available via `tt` (short alias) or `task-tracker` (full name).

### 📝 Add Tasks

Add a new task to your list:

```bash
tt add "Implement authentication feature"
tt add "Review pull requests"
tt add "Write documentation"
```

**Output:**
```
✓ Task added: Implement authentication feature
```

### ✅ Complete Tasks

Mark a task as done by its ID:

```bash
tt done 1
tt done 5
```

**Output:**
```
✓ Task 1 marked as completed
```

### 📋 List Pending Tasks

View all pending tasks in a beautiful table:

```bash
tt list
```

**Output:**
```
                     📋 Pending Tasks                     
┏━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃   ID ┃ Task                           ┃      Created ┃
┡━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│    3 │ Write documentation            │ Jan 02, 2026 │
│    5 │ Review pull requests           │ Jan 01, 2026 │
└──────┴────────────────────────────────┴──────────────┘
```

### ✓ View Completed Tasks

View all completed tasks with their completion dates:

```bash
tt completed
```

**Output:**
```
              ✓ Completed Tasks              
┏━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃   ID ┃ Task                   ┃    Completed ┃
┡━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│    1 │ Implement auth         │ Jan 02, 2026 │
│    2 │ Fix critical bug       │ Jan 01, 2026 │
└──────┴────────────────────────┴──────────────┘
```

### 🔍 Search Tasks

Search for tasks by keyword (searches both pending and completed):

```bash
tt search auth
tt search "pull request"
```

**Output:**
```
                      🔍 Search: 'auth'                      
┏━━━━┳━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃    ┃   ID ┃ Task               ┃   Status   ┃         Date ┃
┡━━━━╇━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ ✓  │    1 │ Implement auth     │    Done    │ Jan 02, 2026 │
│ •  │    3 │ Add authentication │  Pending   │ Jan 02, 2026 │
└────┴──────┴────────────────────┴────────────┴──────────────┘
```

### ✏️ Edit Tasks

Update the content of an existing task:

```bash
tt edit 3 "Implement OAuth2 authentication"
```

**Output:**
```
✓ Task 3 updated successfully
```

### 🗑️ Delete Tasks

Remove a task by its ID:

```bash
tt delete 5
```

**Output:**
```
✓ Task 5 deleted successfully
```

### 📊 Daily Standup Report

Generate a beautiful standup report showing yesterday's completed tasks and today's plan:

```bash
tt standup
```

**Output:**
```
╭──────────────────────── 📊 Daily Standup • Jan 02, 2026 ────────────────────────╮
│                                                                                  │
│  Yesterday Jan 01 (1d ago)                                                       │
│    ✓ Implement authentication                                                    │
│    ✓ Fix critical bug                                                            │
│                                                                                  │
│  Today                                                                           │
│    • Write documentation                                                         │
│    • Review pull requests                                                        │
│    ! Deploy to production overdue                                                │
│                                                                                  │
╰──────────────────────────────────────────────────────────────────────────────────╯
```

**Features:**
- Shows last working day (handles weekends and holidays)
- Highlights overdue tasks with `!` icon
- Displays "X days ago" for weekends/holidays

### ℹ️ Version Info

Check the current version:

```bash
tt version
```

**Output:**
```
ⓘ Task Tracker v0.1.0
```

## 🎯 Daily Workflow Example

```bash
# Monday morning - Add your tasks
tt add "Review PRs from team"
tt add "Implement OAuth login"
tt add "Write unit tests"

# During the day - Complete tasks
tt done 1
tt done 3

# Need to update a task?
tt edit 2 "Implement OAuth2 login with JWT"

# Search for specific tasks
tt search OAuth

# Tuesday morning - Generate standup
tt standup
# Shows:
# ✅ Yesterday: Task 1 and 3 (completed)
# 📋 Today: Task 2 (pending - may show as overdue if old)

# View all completed work
tt completed

# Clean up old tasks
tt delete 5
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
