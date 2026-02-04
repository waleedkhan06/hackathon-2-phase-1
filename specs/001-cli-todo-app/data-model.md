# Data Model: Command-Line Todo Application

## Task Entity

**Name**: Task
**Description**: Represents a single todo item in the application

### Fields
- **id** (int): Unique identifier for the task; sequentially assigned starting from 1
- **title** (str): The title or subject of the task; required field
- **description** (str): Detailed description of the task; optional field
- **status** (str): Current completion status; either "incomplete" or "complete"

### Validation Rules
- **id**: Must be a positive integer; auto-generated sequentially
- **title**: Required; must not be empty or whitespace only
- **description**: Optional; if provided, should be a string
- **status**: Must be either "incomplete" or "complete"; defaults to "incomplete"

### State Transitions
- **Initial State**: status = "incomplete" (default when created)
- **Complete Transition**: status changes from "incomplete" to "complete" when marked as done
- **Incomplete Transition**: status changes from "complete" to "incomplete" when unmarked

## In-Memory Storage Structure

The application stores all tasks in a Python list structure where each element is a dictionary representing a Task entity:

```python
tasks = [
    {
        "id": 1,
        "title": "Sample Task",
        "description": "This is a sample task description",
        "status": "incomplete"
    },
    {
        "id": 2,
        "title": "Another Task",
        "description": "This is another task",
        "status": "complete"
    }
]
```

### Relationships
- The data model is flat with no relationships between tasks
- Each task is independent of others in the system
- Task IDs are unique within the session

### Constraints
- Task IDs are unique within the session
- Task titles must not be empty
- Task status values are restricted to "incomplete" and "complete"
- All data is stored in memory only (non-persistent)