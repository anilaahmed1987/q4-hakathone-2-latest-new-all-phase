# API Contracts: Phase 1 - Console Todo Application

**Feature**: Console-based Todo application with in-memory storage
**Date**: 2026-01-16
**Status**: Draft

## Overview
This document defines the internal API contracts for the Phase 1 Python console Todo application. Since this is a console application with no external API, these contracts represent the internal interfaces between different components of the application.

## Task Model Interface

### Task Class Definition
```python
class Task:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task object

        Args:
            id (int): Unique identifier for the task (auto-incremented)
            title (str): Task title (1-200 characters)
            description (str, optional): Task description (0-500 characters)
            completed (bool, optional): Completion status, defaults to False

        Raises:
            ValueError: If title length is not between 1-200 characters
            ValueError: If description length is not between 0-500 characters
        """
        pass

    @property
    def id(self) -> int:
        """Unique identifier for the task"""
        pass

    @property
    def title(self) -> str:
        """Task title"""
        pass

    @property
    def description(self) -> str:
        """Task description"""
        pass

    @property
    def completed(self) -> bool:
        """Completion status"""
        pass

    @property
    def created_at(self) -> datetime:
        """Timestamp when task was created"""
        pass
```

## Task Manager Service Interface

### TaskManager Class Definition
```python
class TaskManager:
    def __init__(self):
        """Initialize the task manager with empty storage"""
        pass

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the system

        Args:
            title (str): Task title (1-200 characters)
            description (str, optional): Task description (0-500 characters)

        Returns:
            Task: The newly created task with assigned ID and timestamp

        Raises:
            ValueError: If title length is not between 1-200 characters
            ValueError: If description length is not between 0-500 characters
        """
        pass

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the system

        Returns:
            List[Task]: List of all tasks, sorted by ID
        """
        pass

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve a specific task by its ID

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            KeyError: If no task exists with the given ID
        """
        pass

    def update_task_status(self, task_id: int, completed: bool) -> Task:
        """
        Update the completion status of a task

        Args:
            task_id (int): The ID of the task to update
            completed (bool): The new completion status

        Returns:
            Task: The updated task

        Raises:
            KeyError: If no task exists with the given ID
        """
        pass

    def update_task_description(self, task_id: int, description: str) -> Task:
        """
        Update the description of a task

        Args:
            task_id (int): The ID of the task to update
            description (str): New description (0-500 characters)

        Returns:
            Task: The updated task

        Raises:
            KeyError: If no task exists with the given ID
            ValueError: If description length is not between 0-500 characters
        """
        pass

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the system

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted, False otherwise

        Raises:
            KeyError: If no task exists with the given ID
        """
        pass

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task

        Returns:
            int: The next available ID
        """
        pass
```

## Console Interface Contracts

### Menu Functions Interface
```python
def display_main_menu():
    """
    Display the main menu options to the user
    """
    pass

def get_user_choice() -> int:
    """
    Prompt user for menu selection and return their choice

    Returns:
        int: User's menu choice (1-5)

    Raises:
        ValueError: If user enters invalid choice
    """
    pass

def handle_add_task(task_manager: TaskManager):
    """
    Handle the add task workflow

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    pass

def handle_list_tasks(task_manager: TaskManager):
    """
    Handle the list tasks workflow

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    pass

def handle_update_task(task_manager: TaskManager):
    """
    Handle the update task workflow

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    pass

def handle_delete_task(task_manager: TaskManager):
    """
    Handle the delete task workflow

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    pass
```

## Validation Contracts

### Input Validation Functions
```python
def validate_title(title: str) -> bool:
    """
    Validate task title length

    Args:
        title (str): Title to validate

    Returns:
        bool: True if valid, raises ValueError if invalid

    Raises:
        ValueError: If title length is not between 1-200 characters
    """
    pass

def validate_description(description: str) -> bool:
    """
    Validate task description length

    Args:
        description (str): Description to validate

    Returns:
        bool: True if valid, raises ValueError if invalid

    Raises:
        ValueError: If description length is not between 0-500 characters
    """
    pass

def validate_task_id(task_id: int, task_manager: TaskManager) -> bool:
    """
    Validate that a task ID exists in the system

    Args:
        task_id (int): ID to validate
        task_manager (TaskManager): TaskManager instance to check against

    Returns:
        bool: True if valid, raises KeyError if invalid

    Raises:
        KeyError: If no task exists with the given ID
    """
    pass
```

## Error Handling Contracts

### Expected Exceptions
The following exceptions may be raised by the system:

- `ValueError`: For invalid input data (e.g., title/description length)
- `KeyError`: For invalid task IDs (e.g., accessing non-existent tasks)
- `TypeError`: For incorrect argument types passed to functions

### Error Message Format
All error messages should follow this format:
```
"[Error Type]: [Human-readable description of the issue]"
```

Example:
```
"Validation Error: Title must be between 1 and 200 characters"
```