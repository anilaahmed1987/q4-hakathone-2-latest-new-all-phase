from typing import Optional
import sys
import os
import inspect

# Get the current file's directory and add the parent directory to the path
current_dir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from todo_app.models.task import Task
from todo_app.services.task_manager import TaskManager


def display_main_menu():
    """
    Display the main menu options to the user.
    """
    print("\n=== Todo Application ===")
    print("1. Add a new task")
    print("2. List all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Exit")
    print("Choose an option (1-5): ", end="")


def get_user_choice() -> int:
    """
    Prompt user for menu selection and return their choice.

    Returns:
        int: User's menu choice (1-5)

    Raises:
        ValueError: If user enters invalid choice
    """
    try:
        choice = int(input().strip())
        if choice < 1 or choice > 5:
            raise ValueError("Choice must be between 1 and 5")
        return choice
    except ValueError as e:
        if "invalid literal" in str(e):
            raise ValueError("Please enter a number between 1 and 5")
        else:
            raise e


def get_non_empty_input(prompt: str) -> str:
    """
    Get non-empty input from user.

    Args:
        prompt (str): Prompt to display to user

    Returns:
        str: User input (guaranteed non-empty)
    """
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("Input cannot be empty. Please try again.")


def get_optional_input(prompt: str) -> str:
    """
    Get optional input from user (can be empty).

    Args:
        prompt (str): Prompt to display to user

    Returns:
        str: User input (can be empty)
    """
    return input(prompt).strip()


def validate_title(title: str) -> bool:
    """
    Validate task title length.

    Args:
        title (str): Title to validate

    Returns:
        bool: True if valid, raises ValueError if invalid

    Raises:
        ValueError: If title length is not between 1-200 characters
    """
    if len(title) < 1 or len(title) > 200:
        raise ValueError(f"Title must be between 1 and 200 characters, got {len(title)}")
    return True


def validate_description(description: str) -> bool:
    """
    Validate task description length.

    Args:
        description (str): Description to validate

    Returns:
        bool: True if valid, raises ValueError if invalid

    Raises:
        ValueError: If description length is not between 0-500 characters
    """
    if len(description) > 500:
        raise ValueError(f"Description must be between 0 and 500 characters, got {len(description)}")
    return True


def validate_task_id(task_id: int, task_manager: TaskManager) -> bool:
    """
    Validate that a task ID exists in the system.

    Args:
        task_id (int): ID to validate
        task_manager (TaskManager): TaskManager instance to check against

    Returns:
        bool: True if valid, raises KeyError if invalid

    Raises:
        KeyError: If no task exists with the given ID
    """
    try:
        task_manager.get_task_by_id(task_id)
        return True
    except KeyError:
        raise KeyError(f"No task exists with ID: {task_id}")


def handle_add_task(task_manager: TaskManager):
    """
    Handle the add task workflow.

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Enter task title: ")

    # Validate title
    try:
        validate_title(title)
    except ValueError as e:
        print(f"Error: {e}")
        return

    description = get_optional_input("Enter task description (optional, press Enter to skip): ")

    # Validate description
    try:
        validate_description(description)
    except ValueError as e:
        print(f"Error: {e}")
        return

    try:
        task = task_manager.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def handle_list_tasks(task_manager: TaskManager):
    """
    Handle the list tasks workflow.

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    print("\n--- All Tasks ---")
    tasks = task_manager.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(task)


def handle_update_task(task_manager: TaskManager):
    """
    Handle the update task workflow.

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    print("\n--- Update Task ---")

    try:
        task_id_input = input("Enter task ID to update: ").strip()
        if not task_id_input:
            print("Task ID cannot be empty.")
            return

        task_id = int(task_id_input)
        validate_task_id(task_id, task_manager)
    except ValueError:
        print("Error: Please enter a valid task ID (number)")
        return
    except KeyError as e:
        print(f"Error: {e}")
        return

    print("\nWhat would you like to update?")
    print("1. Mark as complete/incomplete")
    print("2. Update description")
    print("3. Update both title and description")
    print("Choose an option (1-3): ", end="")

    try:
        update_choice = int(input().strip())
        if update_choice < 1 or update_choice > 3:
            print("Error: Choice must be between 1 and 3")
            return
    except ValueError:
        print("Error: Please enter a number between 1 and 3")
        return

    try:
        if update_choice == 1:
            # Toggle completion status
            task = task_manager.get_task_by_id(task_id)
            new_status = not task.completed
            task_manager.update_task_status(task_id, new_status)
            status_str = "complete" if new_status else "incomplete"
            print(f"Task {task_id} marked as {status_str}")

        elif update_choice == 2:
            # Update description only
            new_description = get_optional_input("Enter new description (press Enter to keep current): ")
            if new_description:  # Only update if user entered something
                validate_description(new_description)
                task_manager.update_task_description(task_id, new_description)
                print(f"Task {task_id} description updated")
            else:
                print("Description unchanged")

        elif update_choice == 3:
            # Update both title and description
            task = task_manager.get_task_by_id(task_id)

            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            if not new_title:
                new_title = task.title  # Keep current if empty input

            if new_title != task.title:
                validate_title(new_title)

            new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
            if not new_description:
                new_description = task.description  # Keep current if empty input

            if new_description != task.description:
                validate_description(new_description)

            # Update the task
            task_manager.update_task(task_id, title=new_title, description=new_description)
            print(f"Task {task_id} updated successfully")

    except ValueError as e:
        print(f"Error: {e}")
    except KeyError as e:
        print(f"Error: {e}")


def handle_delete_task(task_manager: TaskManager):
    """
    Handle the delete task workflow.

    Args:
        task_manager (TaskManager): Instance of TaskManager to use
    """
    print("\n--- Delete Task ---")

    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        if not task_id_input:
            print("Task ID cannot be empty.")
            return

        task_id = int(task_id_input)
        validate_task_id(task_id, task_manager)
    except ValueError:
        print("Error: Please enter a valid task ID (number)")
        return
    except KeyError as e:
        print(f"Error: {e}")
        return

    print(f"Are you sure you want to delete task {task_id}? This cannot be undone. (y/N): ", end="")
    confirmation = input().strip().lower()

    if confirmation in ['y', 'yes']:
        try:
            task_manager.delete_task(task_id)
            print(f"Task {task_id} deleted successfully")
        except KeyError as e:
            print(f"Error: {e}")
    else:
        print("Deletion cancelled")


def run_cli_loop():
    """
    Run the main CLI loop for the todo application.
    """
    task_manager = TaskManager()

    print("Welcome to the Todo Application!")

    while True:
        try:
            display_main_menu()
            choice = get_user_choice()

            if choice == 1:
                handle_add_task(task_manager)
            elif choice == 2:
                handle_list_tasks(task_manager)
            elif choice == 3:
                handle_update_task(task_manager)
            elif choice == 4:
                handle_delete_task(task_manager)
            elif choice == 5:
                print("Goodbye!")
                sys.exit(0)

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")