"""
Command-line interface for the Todo Console Application.

This module provides the main CLI interface for the todo application.
"""
import argparse
import sys
from typing import List, Optional
from src.services.task_manager import TaskManager


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Todo Console Application - Manage your tasks from the command line"
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add task command
    add_parser = subparsers.add_parser('add', aliases=['a'], help='Add a new task')
    add_parser.add_argument('title', nargs='?', help='Task title')
    add_parser.add_argument('description', nargs='*', help='Task description')

    # List tasks command
    list_parser = subparsers.add_parser('list', aliases=['l'], help='List all tasks')

    # Update task command
    update_parser = subparsers.add_parser('update', aliases=['u'], help='Update a task')
    update_parser.add_argument('id', type=int, help='Task ID')
    update_parser.add_argument('--title', help='New task title')
    update_parser.add_argument('--description', help='New task description')

    # Delete task command
    delete_parser = subparsers.add_parser('delete', aliases=['d'], help='Delete a task')
    delete_parser.add_argument('id', type=int, help='Task ID')

    # Complete task command
    complete_parser = subparsers.add_parser('complete', aliases=['c'], help='Mark task as complete')
    complete_parser.add_argument('id', type=int, help='Task ID')

    # Incomplete task command
    incomplete_parser = subparsers.add_parser('incomplete', aliases=['i'], help='Mark task as incomplete')
    incomplete_parser.add_argument('id', type=int, help='Task ID')

    # Help command
    subparsers.add_parser('help', aliases=['h', '?'], help='Show this help message')

    # Exit command
    subparsers.add_parser('exit', aliases=['quit', 'q'], help='Exit the application')

    return parser


def handle_add_command(task_manager: TaskManager, args) -> None:
    """Handle the add command."""
    if not args.title:
        print("Error: Title is required for adding a task")
        return

    description = ' '.join(args.description) if args.description else None

    try:
        task = task_manager.add_task(args.title, description)
        print(f"Task added with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list_command(task_manager: TaskManager, args) -> None:
    """Handle the list command."""
    tasks = task_manager.list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    for task in tasks:
        status = "x" if task.completed else " "
        description = f" - {task.description}" if task.description else ""
        print(f"{task.id}. [{status}] {task.title}{description}")
    print()


def handle_update_command(task_manager: TaskManager, args) -> None:
    """Handle the update command."""
    title = args.title
    description = args.description

    if title is None and description is None:
        print("Error: At least one of --title or --description must be provided")
        return

    success = task_manager.update_task(args.id, title, description)

    if success:
        print(f"Task {args.id} updated successfully")
    else:
        print(f"Error: Task with ID {args.id} not found")


def handle_delete_command(task_manager: TaskManager, args) -> None:
    """Handle the delete command."""
    success = task_manager.delete_task(args.id)

    if success:
        print(f"Task {args.id} deleted successfully")
    else:
        print(f"Error: Task with ID {args.id} not found")


def handle_complete_command(task_manager: TaskManager, args) -> None:
    """Handle the complete command."""
    success = task_manager.mark_task_complete(args.id)

    if success:
        print(f"Task {args.id} marked as complete")
    else:
        print(f"Error: Task with ID {args.id} not found")


def handle_incomplete_command(task_manager: TaskManager, args) -> None:
    """Handle the incomplete command."""
    success = task_manager.mark_task_incomplete(args.id)

    if success:
        print(f"Task {args.id} marked as incomplete")
    else:
        print(f"Error: Task with ID {args.id} not found")


def handle_help_command(task_manager: TaskManager, args) -> None:
    """Handle the help command."""
    print("\nTodo Console Application Commands:")
    print("  add <title> [description]     - Add a new task")
    print("  list                          - List all tasks")
    print("  update <id> --title <title> --description <description>  - Update a task")
    print("  delete <id>                   - Delete a task")
    print("  complete <id>                 - Mark task as complete")
    print("  incomplete <id>               - Mark task as incomplete")
    print("  uncomplete <id>               - Mark task as incomplete (alias for incomplete)")
    print("  help                          - Show this help message")
    print("  exit                          - Exit the application")
    print("\nShorthand aliases are available for most commands (e.g., 'a' for 'add')")


def handle_exit_command(task_manager: TaskManager, args) -> None:
    """Handle the exit command."""
    print("Goodbye!")
    sys.exit(0)


def handle_interactive_mode(task_manager: TaskManager) -> None:
    """Handle interactive mode where user can enter commands repeatedly."""
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands or 'exit' to quit.")

    while True:
        try:
            user_input = input("\ntodo> ").strip()

            if not user_input:
                continue

            # Parse the user input as if it were command line arguments
            args = user_input.split()

            # Special handling for single-word commands
            if len(args) == 1 and args[0] in ['exit', 'quit', 'q']:
                handle_exit_command(task_manager, None)
            elif len(args) == 1 and args[0] in ['help', 'h', '?']:
                handle_help_command(task_manager, None)
            elif len(args) >= 1 and args[0] in ['list', 'l']:
                # Create a simple namespace object to mimic parsed args
                list_args = argparse.Namespace(command='list')
                handle_list_command(task_manager, list_args)
            elif len(args) >= 2 and args[0] in ['add', 'a']:
                # Handle add command with title and optional description
                title = args[1] if len(args) > 1 else None
                description = ' '.join(args[2:]) if len(args) > 2 else None

                add_args = argparse.Namespace(
                    command='add',
                    title=title,
                    description=[description] if description else []
                )
                handle_add_command(task_manager, add_args)
            elif len(args) >= 2 and args[0] in ['delete', 'd']:
                try:
                    task_id = int(args[1])
                    delete_args = argparse.Namespace(command='delete', id=task_id)
                    handle_delete_command(task_manager, delete_args)
                except ValueError:
                    print(f"Error: '{args[1]}' is not a valid task ID")
            elif len(args) >= 2 and args[0] in ['complete', 'c']:
                try:
                    task_id = int(args[1])
                    complete_args = argparse.Namespace(command='complete', id=task_id)
                    handle_complete_command(task_manager, complete_args)
                except ValueError:
                    print(f"Error: '{args[1]}' is not a valid task ID")
            elif len(args) >= 2 and args[0] in ['incomplete', 'i', 'uncomplete']:
                try:
                    task_id = int(args[1])
                    incomplete_args = argparse.Namespace(command='incomplete', id=task_id)
                    handle_incomplete_command(task_manager, incomplete_args)
                except ValueError:
                    print(f"Error: '{args[1]}' is not a valid task ID")
            else:
                print(f"Unknown command: {user_input}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)
        except EOFError:
            print("\n\nGoodbye!")
            sys.exit(0)


def main() -> None:
    """Main entry point for the application."""
    task_manager = TaskManager()

    # If no command line arguments provided, enter interactive mode
    if len(sys.argv) == 1:
        handle_interactive_mode(task_manager)
        return

    # Parse command line arguments
    parser = create_parser()
    args = parser.parse_args()

    # If no command provided, show help
    if not args.command:
        parser.print_help()
        return

    # Dispatch to appropriate handler
    command_handlers = {
        'add': handle_add_command,
        'list': handle_list_command,
        'update': handle_update_command,
        'delete': handle_delete_command,
        'complete': handle_complete_command,
        'incomplete': handle_incomplete_command,
        'help': handle_help_command,
        'exit': handle_exit_command,
        'a': handle_add_command,  # aliases
        'l': handle_list_command,
        'u': handle_update_command,
        'd': handle_delete_command,
        'c': handle_complete_command,
        'i': handle_incomplete_command,
        'h': handle_help_command,
        'q': handle_exit_command,
        '?': handle_help_command,
    }

    if args.command in command_handlers:
        command_handlers[args.command](task_manager, args)
    else:
        print(f"Unknown command: {args.command}")
        parser.print_help()


if __name__ == "__main__":
    main()