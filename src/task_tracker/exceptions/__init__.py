"""Custom exceptions for the Task Tracker application."""


class TaskTrackerException(Exception):
    """Base exception for all Task Tracker errors."""
    pass


class TaskNotFoundException(TaskTrackerException):
    """Raised when a task is not found in the database."""
    
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class DatabaseConnectionError(TaskTrackerException):
    """Raised when database connection fails."""
    
    def __init__(self, message: str = "Failed to connect to database"):
        super().__init__(message)


class InvalidTaskStatusError(TaskTrackerException):
    """Raised when an invalid task status is provided."""
    
    def __init__(self, status: str):
        self.status = status
        super().__init__(f"Invalid task status: {status}")


class EmptyTaskContentError(TaskTrackerException):
    """Raised when trying to create a task with empty content."""
    
    def __init__(self):
        super().__init__("Task content cannot be empty")
