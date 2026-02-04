"""
Input validation utilities for the Command-Line Todo Application.
Provides functions to validate user inputs and task data.
"""

import re
from typing import Any


def validate_task_title(title: str) -> bool:
    """
    Validate a task title.

    Args:
        title (str): The title to validate

    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not title:
        return False

    if not isinstance(title, str):
        return False

    if not title.strip():
        return False

    # Check if title is too long (optional constraint)
    if len(title) > 100:
        return False

    return True


def validate_task_description(description: str) -> bool:
    """
    Validate a task description.

    Args:
        description (str): The description to validate

    Returns:
        bool: True if the description is valid, False otherwise
    """
    if description is None:
        return True  # Description is optional

    if not isinstance(description, str):
        return False

    # Check if description is too long (optional constraint)
    if len(description) > 1000:
        return False

    return True


def validate_task_id(task_id: Any) -> bool:
    """
    Validate a task ID.

    Args:
        task_id (Any): The ID to validate

    Returns:
        bool: True if the ID is valid, False otherwise
    """
    if task_id is None:
        return False

    if not isinstance(task_id, int):
        try:
            task_id = int(task_id)
        except (ValueError, TypeError):
            return False

    # Task IDs should be positive integers
    if task_id <= 0:
        return False

    return True


def validate_task_status(status: str) -> bool:
    """
    Validate a task status.

    Args:
        status (str): The status to validate

    Returns:
        bool: True if the status is valid, False otherwise
    """
    if not status:
        return False

    if not isinstance(status, str):
        return False

    status_lower = status.lower().strip()
    return status_lower in ["complete", "incomplete", "done", "todo", "pending"]


def normalize_task_status(status: str) -> str:
    """
    Normalize a task status to the standard format (either "complete" or "incomplete").

    Args:
        status (str): The status to normalize

    Returns:
        str: The normalized status ("complete" or "incomplete")
    """
    if not status:
        return "incomplete"

    status_lower = status.lower().strip()

    if status_lower in ["complete", "done"]:
        return "complete"
    elif status_lower in ["incomplete", "todo", "pending"]:
        return "incomplete"
    else:
        # If it's not recognized, default to incomplete
        return "incomplete"


def validate_menu_choice(choice: str, valid_choices: list) -> bool:
    """
    Validate a menu choice against a list of valid choices.

    Args:
        choice (str): The user's menu choice
        valid_choices (list): List of valid choices

    Returns:
        bool: True if the choice is valid, False otherwise
    """
    if not choice:
        return False

    if not isinstance(choice, str):
        return False

    return choice.strip().lower() in [str(c).lower() for c in valid_choices]


def sanitize_input(input_str: str) -> str:
    """
    Sanitize user input by stripping leading/trailing whitespace.

    Args:
        input_str (str): The input string to sanitize

    Returns:
        str: The sanitized string
    """
    if input_str is None:
        return ""

    if not isinstance(input_str, str):
        input_str = str(input_str)

    return input_str.strip()


def is_valid_integer(value: str) -> bool:
    """
    Check if a string represents a valid integer.

    Args:
        value (str): The string to check

    Returns:
        bool: True if the string represents a valid integer, False otherwise
    """
    try:
        int(value)
        return True
    except (ValueError, TypeError):
        return False