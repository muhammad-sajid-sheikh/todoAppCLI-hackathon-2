"""
Unit tests for the Task model in the Todo Console Application.
"""
import pytest
from src.models.task import Task
from src.utils.errors import ValidationError


def test_task_creation_with_title():
    """Test creating a task with a valid title."""
    task = Task(id=1, title="Test task")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description is None
    assert task.completed is False


def test_task_creation_with_description():
    """Test creating a task with title and description."""
    task = Task(id=1, title="Test task", description="Test description")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_task_creation_with_completion_status():
    """Test creating a task with completion status."""
    task = Task(id=1, title="Test task", completed=True)
    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is True


def test_task_creation_empty_title():
    """Test that creating a task with empty title raises an error."""
    with pytest.raises(ValueError):
        Task(id=1, title="")


def test_task_creation_whitespace_title():
    """Test that creating a task with whitespace-only title raises an error."""
    with pytest.raises(ValueError):
        Task(id=1, title="   ")


def test_mark_complete():
    """Test marking a task as complete."""
    task = Task(id=1, title="Test task")
    assert task.completed is False
    task.mark_complete()
    assert task.completed is True


def test_mark_incomplete():
    """Test marking a task as incomplete."""
    task = Task(id=1, title="Test task", completed=True)
    assert task.completed is True
    task.mark_incomplete()
    assert task.completed is False


def test_task_string_representation():
    """Test the string representation of a task."""
    task = Task(id=1, title="Test task")
    assert str(task) == "[ ] 1. Test task"

    task.completed = True
    assert str(task) == "[x] 1. Test task"


def test_task_detailed_string_representation():
    """Test the detailed string representation of a task."""
    task = Task(id=1, title="Test task", description="Test description")
    detailed_str = task.detailed_str()
    assert "ID: 1" in detailed_str
    assert "Title: Test task" in detailed_str
    assert "Description: Test description" in detailed_str
    assert "Status: Pending" in detailed_str

    task.completed = True
    detailed_str = task.detailed_str()
    assert "Status: Completed" in detailed_str