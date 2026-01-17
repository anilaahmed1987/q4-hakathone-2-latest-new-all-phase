from typing import List, Dict
from ..models.task import Task


class TaskManager:
    """
    Manages in-memory storage and CRUD operations for tasks.

    Handles all operations related to task management including adding,
    retrieving, updating, and deleting tasks.
    """

    def __init__(self):
        """Initialize the task manager with empty storage."""
        self._tasks: List[Task] = []
        self._task_lookup: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the system.

        Args:
            title (str): Task title (1-200 characters)
            description (str, optional): Task description (0-500 characters)

        Returns:
            Task: The newly created task with assigned ID and timestamp

        Raises:
            ValueError: If title length is not between 1-200 characters
            ValueError: If description length is not between 0-500 characters
        """
        task_id = self.get_next_id()
        task = Task(task_id, title, description)
        self._tasks.append(task)
        self._task_lookup[task_id] = task
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the system.

        Returns:
            List[Task]: List of all tasks, sorted by ID
        """
        # Sort by ID to maintain consistent ordering
        return sorted(self._tasks, key=lambda x: x.id)

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._task_lookup:
            raise KeyError(f"No task found with ID: {task_id}")
        return self._task_lookup[task_id]

    def update_task_status(self, task_id: int, completed: bool) -> Task:
        """
        Update the completion status of a task.

        Args:
            task_id (int): The ID of the task to update
            completed (bool): The new completion status

        Returns:
            Task: The updated task

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._task_lookup:
            raise KeyError(f"No task found with ID: {task_id}")

        task = self._task_lookup[task_id]
        task.completed = completed
        return task

    def update_task_description(self, task_id: int, description: str) -> Task:
        """
        Update the description of a task.

        Args:
            task_id (int): The ID of the task to update
            description (str): New description (0-500 characters)

        Returns:
            Task: The updated task

        Raises:
            KeyError: If no task exists with the given ID
            ValueError: If description length is not between 0-500 characters
        """
        if task_id not in self._task_lookup:
            raise KeyError(f"No task found with ID: {task_id}")

        # Validate the new description
        Task._validate_description(description)

        task = self._task_lookup[task_id]
        task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the system.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._task_lookup:
            raise KeyError(f"No task found with ID: {task_id}")

        task = self._task_lookup[task_id]
        self._tasks.remove(task)
        del self._task_lookup[task_id]
        return True

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        next_id = self._next_id
        self._next_id += 1
        return next_id

    def update_task(self, task_id: int, title: str = None, description: str = None, completed: bool = None) -> Task:
        """
        Update multiple attributes of a task.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title if updating
            description (str, optional): New description if updating
            completed (bool, optional): New completion status if updating

        Returns:
            Task: The updated task

        Raises:
            KeyError: If no task exists with the given ID
            ValueError: If new title or description don't meet validation requirements
        """
        if task_id not in self._task_lookup:
            raise KeyError(f"No task found with ID: {task_id}")

        task = self._task_lookup[task_id]

        if title is not None:
            Task._validate_title(title)
            task.title = title

        if description is not None:
            Task._validate_description(description)
            task.description = description

        if completed is not None:
            task.completed = completed

        return task