# CLI Contract: Todo Console Application

## Commands

### Add Task
- **Command**: `add` or `a`
- **Arguments**:
  - `title` (required): Task title
  - `description` (optional): Task description
- **Response**: Task created with unique ID and "Pending" status
- **Error Cases**: Title is empty

### List Tasks
- **Command**: `list` or `l`
- **Arguments**: None
- **Response**: Display all tasks with ID, title, and completion status
- **Error Cases**: None (shows message if no tasks exist)

### Update Task
- **Command**: `update` or `u`
- **Arguments**:
  - `id` (required): Task ID
  - `title` (optional): New task title
  - `description` (optional): New task description
- **Response**: Task updated successfully
- **Error Cases**: Task ID doesn't exist

### Delete Task
- **Command**: `delete` or `d`
- **Arguments**:
  - `id` (required): Task ID
- **Response**: Task deleted successfully
- **Error Cases**: Task ID doesn't exist

### Mark Complete
- **Command**: `complete` or `c`
- **Arguments**:
  - `id` (required): Task ID
- **Response**: Task marked as completed
- **Error Cases**: Task ID doesn't exist

### Mark Incomplete
- **Command**: `incomplete` or `i`
- **Arguments**:
  - `id` (required): Task ID
- **Response**: Task marked as pending
- **Error Cases**: Task ID doesn't exist

### Help
- **Command**: `help` or `h` or `?`
- **Arguments**: None
- **Response**: Display help information
- **Error Cases**: None

### Exit
- **Command**: `exit` or `quit` or `q`
- **Arguments**: None
- **Response**: Exit the application
- **Error Cases**: None