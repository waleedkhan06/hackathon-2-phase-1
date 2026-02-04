# API Contract: Todo Application Operations

## Overview
This document defines the functional contracts for all operations in the Command-Line Todo Application. These represent the expected behaviors of the core functions in the todo_manager.py module.

## Task Operations Contract

### Add Task Operation
- **Function**: `add_task(title: str, description: str) -> int`
- **Input**:
  - title: Non-empty string containing task title
  - description: String containing task description (optional)
- **Output**: Integer representing the new task's ID
- **Behavior**:
  - Creates a new task with provided title and description
  - Assigns the next available sequential ID
  - Sets status to "incomplete" by default
  - Returns the ID of the newly created task
- **Validation**:
  - Title must not be empty or consist only of whitespace
- **Error Conditions**:
  - If title is empty, raises ValueError with appropriate message

### View All Tasks Operation
- **Function**: `view_all_tasks() -> List[Dict]`
- **Input**: None
- **Output**: List of dictionaries, each representing a task
- **Behavior**:
  - Returns all tasks in the current session
  - Each task includes id, title, description, and status
- **Guarantees**:
  - Returns an empty list if no tasks exist
  - Preserves the order in which tasks were added

### Update Task Operation
- **Function**: `update_task(task_id: int, new_title: Optional[str], new_description: Optional[str]) -> bool`
- **Input**:
  - task_id: The ID of the task to update
  - new_title: New title for the task (optional)
  - new_description: New description for the task (optional)
- **Output**: Boolean indicating success (True if updated, False if task not found)
- **Behavior**:
  - Updates the specified task with provided new values
  - Only updates provided values (None values are ignored)
- **Validation**:
  - Task ID must exist in the current session
- **Error Conditions**:
  - If task doesn't exist, returns False

### Delete Task Operation
- **Function**: `delete_task(task_id: int) -> bool`
- **Input**: task_id of the task to delete
- **Output**: Boolean indicating success (True if deleted, False if task not found)
- **Behavior**:
  - Removes the specified task from the list
  - Returns True if the task existed and was removed
- **Validation**:
  - Task ID must exist in the current session
- **Error Conditions**:
  - If task doesn't exist, returns False

### Mark Task Status Operation
- **Function**: `mark_task_status(task_id: int, status: str) -> bool`
- **Input**:
  - task_id: The ID of the task to update
  - status: Either "complete" or "incomplete"
- **Output**: Boolean indicating success (True if updated, False if task not found)
- **Behavior**:
  - Updates the status of the specified task
- **Validation**:
  - Task ID must exist in the current session
  - Status must be either "complete" or "incomplete"
- **Error Conditions**:
  - If task doesn't exist or status is invalid, returns False