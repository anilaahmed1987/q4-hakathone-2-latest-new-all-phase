# Phase 1 - Console Todo Application

This is the Phase 1 implementation of the Todo application - a console-based application with in-memory storage.

## Overview

The application provides core todo functionality through an intuitive console interface:
- Create tasks with titles and optional descriptions
- List all tasks with their status and creation timestamp
- Update task completion status and descriptions
- Delete tasks
- All data is stored in-memory (lost when application exits)

## Features

- Menu-driven interface with clear options
- Input validation for titles (1-200 characters) and descriptions (0-500 characters)
- Task completion tracking
- Auto-generated unique IDs and timestamps
- Error handling for invalid inputs and operations

## Prerequisites

- Python 3.8 or higher

## Installation

1. Clone the repository
2. Navigate to the project directory

## Usage

Run the application:
```bash
cd todo_app
python main.py
```

Follow the on-screen menu prompts to manage your tasks.

## Project Structure

```
todo_app/
├── main.py                 # Entry point with main menu loop
├── models/
│   └── task.py            # Task class definition and validation
├── services/
│   └── task_manager.py    # In-memory storage and CRUD operations
├── cli/
│   └── menu.py            # Console interface and user interaction handlers
└── tests/
    ├── unit/
    │   ├── test_task.py
    │   └── test_task_manager.py
    └── integration/
        └── test_cli_flow.py
```

## Running Tests

To run the unit tests:
```bash
pip install pytest
cd todo_app
python -m pytest tests/unit/
```

To run the integration tests:
```bash
python -m pytest tests/integration/
```

To run all tests:
```bash
python -m pytest tests/
```

## Modules

### Task Model
- Defines the Task entity with validation rules
- Validates title length (1-200 characters)
- Validates description length (0-500 characters)
- Auto-generates ID and timestamp

### Task Manager Service
- Handles in-memory storage using Python list/dict
- Implements add_task, get_all_tasks, get_task_by_id, update_task, and delete_task methods
- Includes error handling for invalid IDs

### Console Interface
- Provides user-friendly menu system
- Handles all user interactions
- Includes error handling for invalid inputs

## Validation Rules

- Task titles must be 1-200 characters
- Task descriptions can be 0-500 characters
- Task IDs must exist in the system for update/delete operations
- All inputs are sanitized and validated before processing