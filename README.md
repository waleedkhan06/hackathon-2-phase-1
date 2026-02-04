# Command-Line Todo Application

A simple, in-memory todo application with a menu-driven console interface. This application allows users to manage tasks with add, view, update, delete, and mark complete/incomplete operations.

## Features

- Add tasks with title and description
- View all tasks in a formatted list
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Menu-driven console interface
- In-memory storage (resets on restart)

## Requirements

- Python 3.13 or higher
- No external dependencies (uses only Python standard library)

## Setup

1. Clone or download the repository
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Run the application:
   ```bash
   python src/main.py
   ```

## Usage

After running the application, you'll see a menu with the following options:

1. **Add Task** - Creates a new task with a title and description
   - Prompts for title and description
   - Assigns the next available ID
   - Sets status to "incomplete" by default

2. **View Tasks** - Displays all tasks in a formatted table
   - Shows ID, status marker ([ ] or [x]), title, and description
   - Lists all tasks in the order they were added

3. **Update Task** - Modifies an existing task
   - Prompts for task ID
   - Allows updating title and/or description
   - Validates that the task exists

4. **Delete Task** - Removes a task from the list
   - Prompts for task ID
   - Confirms deletion before removing
   - Validates that the task exists

5. **Mark Task Complete/Incomplete** - Changes task status
   - Prompts for task ID
   - Toggles between complete and incomplete states
   - Validates that the task exists

6. **Quit** - Exits the application
   - Safely terminates the application

## Example Workflow

1. Add a new task:
   - Select option 1 (or 'a')
   - Enter "Buy groceries" as title
   - Enter "Milk, bread, eggs" as description

2. View all tasks:
   - Select option 2 (or 'v')
   - See your task listed with [ ] indicating incomplete status

3. Mark task as complete:
   - Select option 5 (or 'm')
   - Enter the task ID
   - Choose 'c' for complete
   - See the status change to [x] when viewing tasks

## Error Handling

The application gracefully handles various error conditions:
- Invalid menu selections: Prompts user to try again
- Non-existent task IDs: Shows appropriate error message
- Empty titles: Prevents creation of invalid tasks
- Invalid input: Provides helpful error messages

## Project Structure

```
src/
├── main.py               # Main CLI entry point with menu loop
├── todo_manager.py       # Core task management logic (CRUD operations)
├── models/
│   └── task.py          # Task data model definition
└── utils/
    └── validators.py     # Input validation functions
```

## Development

This application was developed following the Agentic Dev Stack workflow:
1. Specification → Generate plan → Break into tasks → Implement via Claude Code

All code was generated using Claude Code with a focus on clean code principles, PEP 8 compliance, type hints, and proper documentation.

## License

This project is open source and available under the MIT License.