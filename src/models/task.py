"""
Task data model for the Todo Console Application.

This module defines the Task data class with id, title, description, and completed fields.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - ID: Unique identifier assigned automatically
    - Title: Required text describing the task
    - Description: Optional text with additional details
    - Status: Completion status (Pending/Completed)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate that the title is not empty."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")

    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False

    def __str__(self):
        """String representation of the task."""
        status = "x" if self.completed else " "
        return f"[{status}] {self.id}. {self.title}"

    def detailed_str(self):
        """Detailed string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        result = f"ID: {self.id}\n"
        result += f"Title: {self.title}\n"
        result += f"Status: {status}\n"
        if self.description:
            result += f"Description: {self.description}\n"
        return result