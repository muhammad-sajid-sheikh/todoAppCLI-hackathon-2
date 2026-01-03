"""
Error handling base classes for the Todo Console Application.
"""


class TodoAppError(Exception):
    """Base exception class for the Todo Console Application."""
    pass


class TaskNotFoundError(TodoAppError):
    """Raised when a task with a specified ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskError(TodoAppError):
    """Raised when a task is invalid (e.g., empty title)."""
    def __init__(self, message: str):
        super().__init__(message)


class ValidationError(TodoAppError):
    """Raised when input validation fails."""
    def __init__(self, message: str):
        super().__init__(message)