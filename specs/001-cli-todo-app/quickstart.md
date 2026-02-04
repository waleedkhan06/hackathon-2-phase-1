# Quickstart Guide: Command-Line Todo Application

## Setup Instructions

1. **Environment Setup**
   ```bash
   # Create virtual environment
   uv venv

   # Activate virtual environment
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Project Structure**
   After implementation, your project will have the following structure:
   ```
   src/
   ├── main.py               # Main CLI entry point with menu loop
   ├── todo_manager.py       # Core task management logic (CRUD operations)
   ├── models/
   │   └── task.py          # Task data model definition
   └── utils/
       └── validators.py     # Input validation functions
   ```

## Running the Application

```bash
# Run the todo application
uv run src/main.py
```

## Basic Usage

Once the application is running, you'll see a menu with the following options:

1. **Add Task**: Creates a new task with a title and description
   - Prompts for title and description
   - Assigns the next available ID
   - Sets status to "incomplete" by default

2. **View Tasks**: Displays all tasks in a formatted table
   - Shows ID, status marker ([ ] or [x]), title, and description
   - Lists all tasks in the order they were added

3. **Update Task**: Modifies an existing task
   - Prompts for task ID
   - Allows updating title and/or description
   - Validates that the task exists

4. **Delete Task**: Removes a task from the list
   - Prompts for task ID
   - Confirms deletion before removing
   - Validates that the task exists

5. **Mark Complete/Incomplete**: Changes task status
   - Prompts for task ID
   - Toggles between complete and incomplete states
   - Validates that the task exists

6. **Quit**: Exits the application
   - Safely terminates the application

## Example Workflow

1. Add a new task:
   - Select option 1
   - Enter "Buy groceries" as title
   - Enter "Milk, bread, eggs" as description

2. View all tasks:
   - Select option 2
   - See your task listed with [ ] indicating incomplete status

3. Mark task as complete:
   - Select option 5
   - Enter the task ID
   - See the status change to [x] when viewing tasks

## Error Handling

The application gracefully handles various error conditions:
- Invalid menu selections: Prompts user to try again
- Non-existent task IDs: Shows appropriate error message
- Empty titles: Prevents creation of invalid tasks
- Invalid input: Provides helpful error messages

## Validation Checks

Before considering the application complete, verify:

- [ ] Users can add tasks with title and description in under 30 seconds
- [ ] Users can view all tasks in a formatted list within 1 second
- [ ] Users can successfully update task details by ID with 100% success rate
- [ ] Users can delete tasks by ID with 100% success rate
- [ ] Users can mark tasks complete/incomplete by ID with 100% success rate
- [ ] Application handles invalid inputs gracefully without crashing
- [ ] 95% of all attempted operations complete successfully with appropriate feedback