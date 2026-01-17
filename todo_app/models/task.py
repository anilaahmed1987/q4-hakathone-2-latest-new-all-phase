from datetime import datetime
from typing import Optional


class Task:
    """
    Represents a single todo task with validation.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Task title (1-200 characters)
        description (str): Task description (optional, 0-500 characters)
        completed (bool): Completion status (defaults to False)
        created_at (datetime): Timestamp when task was created
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task object.

        Args:
            id (int): Unique identifier for the task (auto-incremented)
            title (str): Task title (1-200 characters)
            description (str, optional): Task description (0-500 characters)
            completed (bool, optional): Completion status, defaults to False

        Raises:
            ValueError: If title length is not between 1-200 characters
            ValueError: If description length is not between 0-500 characters
        """
        self._validate_title(title)
        self._validate_description(description)

        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()

    @staticmethod
    def _validate_title(title: str) -> None:
        """
        Validate task title length.

        Args:
            title (str): Title to validate

        Raises:
            ValueError: If title length is not between 1-200 characters
        """
        if not isinstance(title, str):
            raise ValueError("Title must be a string")

        if len(title) < 1 or len(title) > 200:
            raise ValueError(f"Title must be between 1 and 200 characters, got {len(title)}")

    @staticmethod
    def _validate_description(description: str) -> None:
        """
        Validate task description length.

        Args:
            description (str): Description to validate

        Raises:
            ValueError: If description length is not between 0-500 characters
        """
        if not isinstance(description, str):
            raise ValueError("Description must be a string")

        if len(description) < 0 or len(description) > 500:
            raise ValueError(f"Description must be between 0 and 500 characters, got {len(description)}")

    def __str__(self) -> str:
        """
        String representation of the task for display purposes.

        Returns:
            str: Formatted string representation of the task
        """
        status = "✓" if self.completed else "○"
        return f"ID: {self.id} | Title: {self.title} | Status: {status} | Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"

    def __repr__(self) -> str:
        """
        Developer-friendly representation of the task.

        Returns:
            str: Detailed string representation of the task
        """
        return (f"Task(id={self.id}, title='{self.title}', "
                f"description='{self.description[:20]}...', "
                f"completed={self.completed}, created_at={self.created_at})")