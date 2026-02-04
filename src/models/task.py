"""
Task data model for the Command-Line Todo Application.
Represents a single todo item with id, title, description, and status.
"""

from typing import Dict, Any


def create_task(id_num: int, title: str, description: str = "", status: str = "incomplete") -> Dict[str, Any]:
    """
    Create a new task dictionary with the given parameters.

    Args:
        id_num (int): Unique identifier for the task
        title (str): The title or subject of the task
        description (str): Detailed description of the task (optional)
        status (str): Current completion status, either "incomplete" or "complete"

    Returns:
        Dict[str, Any]: A dictionary representing the task

    Raises:
        ValueError: If title is empty or status is not "incomplete" or "complete"
    """
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty or consist only of whitespace")

    if status not in ["incomplete", "complete"]:
        raise ValueError(f"Status must be 'incomplete' or 'complete', got '{status}'")

    return {
        "id": id_num,
        "title": title.strip(),
        "description": description.strip() if description else "",
        "status": status
    }


def validate_task_data(title: str, description: str = "", status: str = "incomplete") -> bool:
    """
    Validate task data before creation or update.

    Args:
        title (str): Task title to validate
        description (str): Task description to validate
        status (str): Task status to validate

    Returns:
        bool: True if data is valid, False otherwise
    """
    if not title or not title.strip():
        return False

    if status not in ["incomplete", "complete"]:
        return False

    return True