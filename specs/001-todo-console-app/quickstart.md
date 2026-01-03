# Quickstart Guide: Todo Console Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (or `pip install -r requirements.txt`)

## Running the Application
```bash
python src/cli/main.py
```

## Basic Usage
1. Run the application
2. Use commands to manage tasks:
   - `add "Task title" "Optional description"` - Add a new task
   - `list` - View all tasks
   - `update 1 "New title" "New description"` - Update task with ID 1
   - `complete 1` - Mark task with ID 1 as complete
   - `incomplete 1` - Mark task with ID 1 as incomplete
   - `delete 1` - Delete task with ID 1
   - `help` - Show available commands
   - `exit` - Exit the application

## Example Workflow
```
> add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1
> add "Walk the dog"
Task added with ID: 2
> list
1. [ ] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog
> complete 1
Task 1 marked as complete
> list
1. [x] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog
> exit
```