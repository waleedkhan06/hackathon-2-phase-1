"""
TodoManager class for the Command-Line Todo Application.
Handles all task management operations in memory.
"""

import os
import sys

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from typing import List, Dict, Any, Optional
from models.task import create_task, validate_task_data


class TodoManager:
    """
    Manages todo tasks in memory with CRUD operations.
    """

    def __init__(self):
        """Initialize the TodoManager with an empty task list."""
        self.tasks: List[Dict[str, Any]] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> int:
        """
        Add a new task with the given title and description.

        Args:
            title (str): The title of the task
            description (str): The description of the task (optional)

        Returns:
            int: The ID of the newly created task

        Raises:
            ValueError: If title is empty or consists only of whitespace
        """
        if not validate_task_data(title, description):
            raise ValueError("Invalid task data: title cannot be empty")

        task = create_task(self.next_id, title, description, "incomplete")
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1
        return task_id

    def view_all_tasks(self) -> List[Dict[str, Any]]:
        """
        Get all tasks in the system.

        Returns:
            List[Dict[str, Any]]: A list of all task dictionaries
        """
        return self.tasks.copy()

    def update_task(self, task_id: int, new_title: Optional[str] = None,
                    new_description: Optional[str] = None) -> bool:
        """
        Update an existing task with new title and/or description.

        Args:
            task_id (int): The ID of the task to update
            new_title (str, optional): New title for the task
            new_description (str, optional): New description for the task

        Returns:
            bool: True if the task was updated, False if task was not found
        """
        task_index = self._find_task_index(task_id)
        if task_index == -1:
            return False

        task = self.tasks[task_index]

        if new_title is not None:
            if not new_title.strip():
                raise ValueError("Task title cannot be empty or consist only of whitespace")
            task["title"] = new_title.strip()

        if new_description is not None:
            task["description"] = new_description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        task_index = self._find_task_index(task_id)
        if task_index == -1:
            return False

        del self.tasks[task_index]
        return True

    def mark_task_status(self, task_id: int, status: str) -> bool:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id (int): The ID of the task to update
            status (str): The new status, either "complete" or "incomplete"

        Returns:
            bool: True if the task status was updated, False if task was not found
                  or status is invalid
        """
        if status not in ["complete", "incomplete"]:
            return False

        task_index = self._find_task_index(task_id)
        if task_index == -1:
            return False

        self.tasks[task_index]["status"] = status
        return True

    def get_task_by_id(self, task_id: int) -> Optional[Dict[str, Any]]:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Dict[str, Any]]: The task dictionary if found, None otherwise
        """
        task_index = self._find_task_index(task_id)
        if task_index == -1:
            return None

        return self.tasks[task_index].copy()

    def _find_task_index(self, task_id: int) -> int:
        """
        Find the index of a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            int: The index of the task if found, -1 otherwise
        """
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                return i
        return -1

    def get_next_available_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self.next_id