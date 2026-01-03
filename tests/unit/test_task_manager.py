"""
Unit tests for the TaskManager in the Todo Console Application.
"""
import pytest
from src.services.task_manager import TaskManager
from src.models.task import Task


def test_add_task():
    """Test adding a task."""
    manager = TaskManager()
    task = manager.add_task("Test task")

    assert len(manager.list_tasks()) == 1
    assert task.id == 1
    assert task.title == "Test task"
    assert task.completed is False


def test_add_task_with_description():
    """Test adding a task with description."""
    manager = TaskManager()
    task = manager.add_task("Test task", "Test description")

    assert len(manager.list_tasks()) == 1
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"


def test_add_task_empty_title():
    """Test that adding a task with empty title raises an error."""
    manager = TaskManager()
    with pytest.raises(ValueError):
        manager.add_task("")


def test_list_tasks():
    """Test listing tasks."""
    manager = TaskManager()
    manager.add_task("Task 1")
    manager.add_task("Task 2")

    tasks = manager.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"


def test_get_task_by_id():
    """Test getting a task by ID."""
    manager = TaskManager()
    task = manager.add_task("Test task")

    found_task = manager.get_task_by_id(task.id)
    assert found_task is not None
    assert found_task.id == task.id
    assert found_task.title == task.title


def test_get_task_by_id_not_found():
    """Test getting a task that doesn't exist."""
    manager = TaskManager()
    manager.add_task("Test task")

    found_task = manager.get_task_by_id(999)
    assert found_task is None


def test_update_task_title():
    """Test updating a task's title."""
    manager = TaskManager()
    task = manager.add_task("Original title")

    result = manager.update_task(task.id, title="New title")
    assert result is True

    updated_task = manager.get_task_by_id(task.id)
    assert updated_task.title == "New title"


def test_update_task_description():
    """Test updating a task's description."""
    manager = TaskManager()
    task = manager.add_task("Test task", "Original description")

    result = manager.update_task(task.id, description="New description")
    assert result is True

    updated_task = manager.get_task_by_id(task.id)
    assert updated_task.description == "New description"


def test_update_task_both_fields():
    """Test updating both title and description."""
    manager = TaskManager()
    task = manager.add_task("Original title", "Original description")

    result = manager.update_task(task.id, title="New title", description="New description")
    assert result is True

    updated_task = manager.get_task_by_id(task.id)
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_update_task_not_found():
    """Test updating a task that doesn't exist."""
    manager = TaskManager()
    result = manager.update_task(999, title="New title")
    assert result is False


def test_delete_task():
    """Test deleting a task."""
    manager = TaskManager()
    task = manager.add_task("Test task")

    result = manager.delete_task(task.id)
    assert result is True
    assert len(manager.list_tasks()) == 0


def test_delete_task_not_found():
    """Test deleting a task that doesn't exist."""
    manager = TaskManager()
    result = manager.delete_task(999)
    assert result is False


def test_toggle_task_completion():
    """Test toggling a task's completion status."""
    manager = TaskManager()
    task = manager.add_task("Test task")

    # Initially pending
    assert task.completed is False

    # Toggle to complete
    result = manager.toggle_task_completion(task.id)
    assert result is True

    toggled_task = manager.get_task_by_id(task.id)
    assert toggled_task.completed is True

    # Toggle back to pending
    result = manager.toggle_task_completion(task.id)
    assert result is True

    toggled_task = manager.get_task_by_id(task.id)
    assert toggled_task.completed is False


def test_toggle_task_completion_not_found():
    """Test toggling completion for a task that doesn't exist."""
    manager = TaskManager()
    result = manager.toggle_task_completion(999)
    assert result is False


def test_mark_task_complete():
    """Test explicitly marking a task as complete."""
    manager = TaskManager()
    task = manager.add_task("Test task")

    result = manager.mark_task_complete(task.id)
    assert result is True

    completed_task = manager.get_task_by_id(task.id)
    assert completed_task.completed is True


def test_mark_task_incomplete():
    """Test explicitly marking a task as incomplete."""
    manager = TaskManager()
    task = manager.add_task("Test task")
    task.completed = True  # Mark as complete first

    result = manager.mark_task_incomplete(task.id)
    assert result is True

    incomplete_task = manager.get_task_by_id(task.id)
    assert incomplete_task.completed is False


def test_unique_ids():
    """Test that tasks get unique IDs."""
    manager = TaskManager()
    task1 = manager.add_task("Task 1")
    task2 = manager.add_task("Task 2")
    task3 = manager.add_task("Task 3")

    ids = [task1.id, task2.id, task3.id]
    assert len(ids) == len(set(ids))  # All IDs should be unique
    assert ids == [1, 2, 3]  # IDs should be sequential starting from 1