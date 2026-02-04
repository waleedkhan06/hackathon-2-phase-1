#!/usr/bin/env python3
"""
Main CLI application for the Command-Line Todo Application.
Provides a menu-driven interface for managing todo tasks.
"""

import sys
import os
from typing import Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from todo_manager import TodoManager
from utils.validators import (
    validate_task_title,
    validate_task_description,
    validate_task_id,
    sanitize_input
)


class TodoApp:
    """
    Main application class that handles the CLI interface for the todo application.
    """

    def __init__(self):
        """Initialize the TodoApp with a TodoManager instance."""
        self.manager = TodoManager()

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Command-Line Todo Application!")
        print("Manage your tasks efficiently in memory.")

        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip().lower()

            if choice in ['q', 'quit', 'exit']:
                print("Thank you for using the Todo Application. Goodbye!")
                sys.exit(0)
            elif choice in ['1', 'add', 'a']:
                self.add_task()
            elif choice in ['2', 'view', 'v']:
                self.view_tasks()
            elif choice in ['3', 'update', 'u']:
                self.update_task()
            elif choice in ['4', 'delete', 'd']:
                self.delete_task()
            elif choice in ['5', 'mark', 'm']:
                self.mark_task_status()
            else:
                print("Invalid choice. Please select a valid option.\n")

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n--- Todo Application Menu ---")
        print("1. Add Task (a)")
        print("2. View Tasks (v)")
        print("3. Update Task (u)")
        print("4. Delete Task (d)")
        print("5. Mark Task Complete/Incomplete (m)")
        print("q. Quit (q)")
        print("---------------------------")

    def add_task(self):
        """
        Handle the add task functionality.
        """
        print("\n--- Add New Task ---")

        while True:
            title = input("Enter task title: ").strip()
            if not title:
                print("Task title cannot be empty. Please try again.")
                continue

            if not validate_task_title(title):
                print("Invalid task title. Title cannot be empty or too long. Please try again.")
                continue

            break

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if description and not validate_task_description(description):
            print("Invalid task description. Description is too long. Using empty description.")
            description = ""

        try:
            task_id = self.manager.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}\n")
        except ValueError as e:
            print(f"Error adding task: {e}\n")

    def view_tasks(self):
        """
        Handle the view tasks functionality.
        """
        print("\n--- View All Tasks ---")
        tasks = self.manager.view_all_tasks()

        if not tasks:
            print("No tasks found.\n")
            return

        print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
        print("-" * 70)

        for task in tasks:
            status_marker = "[x]" if task["status"] == "complete" else "[ ]"
            title = task["title"][:27] + "..." if len(task["title"]) > 30 else task["title"]
            description = task["description"][:30] + "..." if len(task["description"]) > 30 else task["description"]
            print(f"{task['id']:<4} {status_marker:<8} {title:<30} {description}")

        print()

    def update_task(self):
        """
        Handle the update task functionality.
        """
        print("\n--- Update Task ---")

        if not self.manager.view_all_tasks():
            print("No tasks found. Cannot update.\n")
            return

        while True:
            task_id_input = input("Enter task ID to update: ").strip()
            if not task_id_input:
                print("Task ID cannot be empty. Please try again.")
                continue

            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue

            task_id = int(task_id_input)
            break

        # Check if task exists
        task = self.manager.get_task_by_id(task_id)
        if not task:
            print(f"No task found with ID: {task_id}\n")
            return

        print(f"Current task: {task['title']} - {task['description']}")

        new_title = input(f"Enter new title (current: '{task['title']}', press Enter to keep current): ").strip()
        new_description = input(f"Enter new description (current: '{task['description']}', press Enter to keep current): ").strip()

        # Use None to indicate no change if user presses Enter
        updated_title = sanitize_input(new_title) if new_title else None
        updated_description = sanitize_input(new_description) if new_description else None

        try:
            success = self.manager.update_task(task_id, updated_title, updated_description)
            if success:
                print(f"Task {task_id} updated successfully.\n")
            else:
                print(f"Failed to update task {task_id}.\n")
        except ValueError as e:
            print(f"Error updating task: {e}\n")

    def delete_task(self):
        """
        Handle the delete task functionality.
        """
        print("\n--- Delete Task ---")

        if not self.manager.view_all_tasks():
            print("No tasks found. Cannot delete.\n")
            return

        while True:
            task_id_input = input("Enter task ID to delete: ").strip()
            if not task_id_input:
                print("Task ID cannot be empty. Please try again.")
                continue

            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue

            task_id = int(task_id_input)
            break

        # Check if task exists
        task = self.manager.get_task_by_id(task_id)
        if not task:
            print(f"No task found with ID: {task_id}\n")
            return

        confirm = input(f"Are you sure you want to delete task '{task['title']}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            success = self.manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully.\n")
            else:
                print(f"Failed to delete task {task_id}.\n")
        else:
            print("Deletion cancelled.\n")

    def mark_task_status(self):
        """
        Handle the mark task status functionality.
        """
        print("\n--- Mark Task Status ---")

        if not self.manager.view_all_tasks():
            print("No tasks found. Cannot mark status.\n")
            return

        while True:
            task_id_input = input("Enter task ID to mark: ").strip()
            if not task_id_input:
                print("Task ID cannot be empty. Please try again.")
                continue

            if not validate_task_id(task_id_input):
                print("Invalid task ID. Please enter a positive integer.")
                continue

            task_id = int(task_id_input)
            break

        # Check if task exists
        task = self.manager.get_task_by_id(task_id)
        if not task:
            print(f"No task found with ID: {task_id}\n")
            return

        print(f"Current task: {task['title']} - Status: {task['status']}")

        while True:
            status_choice = input("Mark as (c)omplete or (i)ncomplete? (c/i): ").strip().lower()
            if status_choice in ['c', 'complete', 'done']:
                new_status = "complete"
                break
            elif status_choice in ['i', 'incomplete', 'todo']:
                new_status = "incomplete"
                break
            else:
                print("Invalid choice. Please enter 'c' for complete or 'i' for incomplete.")

        success = self.manager.mark_task_status(task_id, new_status)
        if success:
            print(f"Task {task_id} marked as {new_status} successfully.\n")
        else:
            print(f"Failed to update task {task_id} status.\n")


def main():
    """
    Main function to run the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()