# Data Model: Todo Console Application

## Task Entity

### Fields
- **id**: Integer (Unique identifier, auto-generated)
- **title**: String (Required, non-empty)
- **description**: String (Optional, nullable)
- **completed**: Boolean (Default: False)

### Validation Rules
- Title must not be empty when creating a new task
- ID must be unique within the application session
- Completed status is a boolean value (True for completed, False for pending)

### State Transitions
- Pending (completed=False) → Completed (completed=True) when marked complete
- Completed (completed=True) → Pending (completed=False) when marked incomplete

## In-Memory Storage
- **Storage Type**: List of Task objects
- **Access Pattern**: Sequential search by ID
- **Lifetime**: Application runtime only (no persistence)
- **Thread Safety**: Not required (single-user application)