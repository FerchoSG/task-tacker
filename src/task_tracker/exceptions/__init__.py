class TaskTrackerException(Exception):
    pass


class TaskNotFoundException(TaskTrackerException):
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class DatabaseConnectionError(TaskTrackerException):
    def __init__(self, message: str = "Failed to connect to database"):
        super().__init__(message)


class InvalidTaskStatusError(TaskTrackerException):
    def __init__(self, status: str):
        self.status = status
        super().__init__(f"Invalid task status: {status}")


class EmptyTaskContentError(TaskTrackerException):
    def __init__(self):
        super().__init__("Task content cannot be empty")
