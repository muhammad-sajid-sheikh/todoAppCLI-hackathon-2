# Todo Console Application

A command-line Todo application using Python that stores all tasks in memory and demonstrates basic CRUD functionality.

## Features

- Add new tasks with title and optional description
- View all tasks with ID, title, and completion status
- Update task title and/or description
- Delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (tasks exist only during runtime)

## Prerequisites

- Python 3.13+
- UV package manager (optional, for virtual environment management)

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies:

```bash
pip install -e .
# or if using uv:
uv pip install -e .
```

## Usage

### Command Line Interface

The application provides both interactive and command-line interfaces:

#### Interactive Mode
Run the application without arguments to enter interactive mode:
```bash
python -m src.cli.main
# or if installed as a package:
todo
```

In interactive mode, you can enter commands like:
- `add Buy groceries Milk, bread, eggs`
- `list`
- `complete 1`
- `update 1 --title "New title" --description "New description"`
- `delete 1`
- `help`
- `exit`

#### Direct Commands
You can also run specific commands directly:

```bash
# Add a task
python -m src.cli.main add "Buy groceries" "Milk, bread, eggs"

# List all tasks
python -m src.cli.main list

# Mark task as complete
python -m src.cli.main complete 1

# Update a task
python -m src.cli.main update 1 --title "Updated title" --description "Updated description"

# Delete a task
python -m src.cli.main delete 1
```

### Available Commands

- `add <title> [description]` - Add a new task
- `list` - List all tasks
- `update <id> --title <title> --description <description>` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show help information
- `exit` - Exit the application

Shorthand aliases are available for most commands:
- `a` for `add`
- `l` for `list`
- `u` for `update`
- `d` for `delete`
- `c` for `complete`
- `i` for `incomplete`
- `h` or `?` for `help`
- `q` for `quit`

## Project Structure

```
src/
├── models/
│   └── task.py          # Task data model
├── services/
│   └── task_manager.py  # Core task management logic
├── cli/
│   └── main.py          # Command-line interface
└── utils/
    └── errors.py        # Error handling classes
```

## Development

### Running Tests

```bash
pytest
```

### Project Setup

This project follows the agentic development workflow:
1. Specification → 2. Planning → 3. Tasks → 4. Implementation → 5. Review

## License

This project is part of the Hackathon Todo System and follows the project's constitution for spec-driven development.