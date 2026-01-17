# Quickstart Guide: Phase 1 - Console Todo Application

**Feature**: Console-based Todo application with in-memory storage
**Date**: 2026-01-16
**Status**: Completed

## Overview
This guide provides instructions for setting up and running the Phase 1 Python console Todo application. The application provides core todo functionality through an intuitive console interface.

## Prerequisites
- Python 3.8 or higher installed on your system
- Basic familiarity with command-line interfaces

## Setup Instructions

### 1. Clone or Access the Repository
Navigate to the project directory where the todo application is located.

### 2. Verify Python Installation
Check that Python is properly installed:
```bash
python --version
```
or
```bash
python3 --version
```

### 3. Install Dependencies (if any)
For Phase 1, the application uses only built-in Python libraries, so no additional installation is required:
```bash
# No installation needed for Phase 1
```

## Running the Application

### 1. Navigate to the Application Directory
```bash
cd todo_app
```

### 2. Run the Application
```bash
python main.py
```
or
```bash
python3 main.py
```

## Using the Application

Once the application starts, you'll see a menu with the following options:

```
=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5):
```

### Adding a Task
1. Select option `1` to add a new task
2. Enter the task title (1-200 characters)
3. Optionally enter a task description (0-500 characters, press Enter to skip)
4. The task will be created with an auto-generated ID and timestamp

### Listing Tasks
1. Select option `2` to view all tasks
2. The application will display all tasks with their:
   - ID number
   - Title
   - Completion status
   - Creation timestamp

### Updating a Task
1. Select option `3` to update a task
2. Enter the task ID you want to update
3. Choose what to update:
   - Mark as complete/incomplete
   - Update the description
4. Follow the prompts to complete the update

### Deleting a Task
1. Select option `4` to delete a task
2. Enter the task ID you want to delete
3. Confirm the deletion when prompted
4. The task will be permanently removed from memory

### Exiting the Application
1. Select option `5` to exit
2. The application will terminate cleanly

## Features

### Task Management
- Create tasks with titles and optional descriptions
- Track completion status for each task
- Automatic timestamping of task creation
- Unique ID assignment for each task

### Validation
- Automatic validation of title length (1-200 characters)
- Automatic validation of description length (0-500 characters)
- Error handling for invalid inputs and task IDs
- Clear error messages for user guidance

### User Experience
- Intuitive menu-driven interface
- Clear prompts and instructions
- Immediate feedback for all operations
- Graceful error handling without crashes

## Example Usage Session

```
=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5): 1
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs, and fruit
Task added successfully with ID: 1

=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5): 2
All tasks:
ID: 1 | Title: Buy groceries | Completed: False | Created: 2026-01-16 10:30:45

=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5): 3
Enter task ID to update: 1
What would you like to update?
1. Mark as complete/incomplete
2. Update description
Choose an option (1-2): 1
Task 1 marked as complete

=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5): 2
All tasks:
ID: 1 | Title: Buy groceries | Completed: True | Created: 2026-01-16 10:30:45

=== Todo Application ===
1. Add a new task
2. List all tasks
3. Update a task
4. Delete a task
5. Exit
Choose an option (1-5): 5
Goodbye!
```

## Troubleshooting

### Common Issues
- **Python not found**: Ensure Python 3.8+ is installed and in your PATH
- **Permission errors**: Run with appropriate permissions for the directory
- **Application crashes**: Verify input lengths match validation requirements

### Validation Messages
- "Title must be between 1 and 200 characters" - Enter a title of appropriate length
- "Description must be between 0 and 500 characters" - Enter a description of appropriate length
- "Invalid task ID" - Verify the task exists before updating/deleting

## Limitations

### Phase 1 Constraints
- Data is stored only in memory (lost when application exits)
- Single-user application
- No persistent storage
- No network connectivity
- Console-only interface

## Next Phases
This Phase 1 application serves as the foundation for future enhancements including:
- Persistent storage (Phase 2)
- Web interface (Phase 2)
- Authentication (Phase 2)
- Advanced features (Phase 5)