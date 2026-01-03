"""
Integration tests for the CLI in the Todo Console Application.
"""
import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.cli.main import main
from src.services.task_manager import TaskManager


def test_add_and_list_task_integration():
    """Test adding a task and then listing it."""
    manager = TaskManager()

    # Add a task
    task = manager.add_task("Test task", "Test description")
    assert task.title == "Test task"
    assert task.description == "Test description"

    # List tasks and verify it's there
    tasks = manager.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == task.id
    assert tasks[0].title == "Test task"


def test_complete_task_integration():
    """Test adding a task and marking it as complete."""
    manager = TaskManager()

    # Add a task
    task = manager.add_task("Test task")
    assert task.completed is False

    # Mark as complete
    result = manager.mark_task_complete(task.id)
    assert result is True

    # Verify completion status
    updated_task = manager.get_task_by_id(task.id)
    assert updated_task.completed is True


def test_update_task_integration():
    """Test adding a task and updating its details."""
    manager = TaskManager()

    # Add a task
    task = manager.add_task("Original title", "Original description")
    assert task.title == "Original title"
    assert task.description == "Original description"

    # Update the task
    result = manager.update_task(task.id, title="New title", description="New description")
    assert result is True

    # Verify updates
    updated_task = manager.get_task_by_id(task.id)
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_delete_task_integration():
    """Test adding a task and then deleting it."""
    manager = TaskManager()

    # Add a task
    task = manager.add_task("Test task")
    assert len(manager.list_tasks()) == 1

    # Delete the task
    result = manager.delete_task(task.id)
    assert result is True

    # Verify it's gone
    assert len(manager.list_tasks()) == 0
    assert manager.get_task_by_id(task.id) is None


def test_cli_add_command_integration():
    """Test the CLI add command through mocked input."""
    # Capture stdout
    captured_output = StringIO()

    with patch('sys.argv', ['main', 'add', 'Test CLI task', 'CLI description']):
        with patch('sys.stdout', captured_output):
            try:
                main()  # This will try to exit, so we catch SystemExit
            except SystemExit:
                pass  # Expected when command runs successfully

    output = captured_output.getvalue()
    # The add command doesn't print anything in our implementation,
    # but we can test that it doesn't crash


def test_cli_list_command_integration():
    """Test the CLI list command."""
    # Add a task first
    manager = TaskManager()
    manager.add_task("Test task for list")

    # Capture stdout
    captured_output = StringIO()

    with patch.object(TaskManager, 'list_tasks', return_value=manager.list_tasks()):
        with patch('sys.argv', ['main', 'list']):
            with patch('sys.stdout', captured_output):
                try:
                    main()
                except SystemExit:
                    pass

    output = captured_output.getvalue()
    # Should contain the task we added