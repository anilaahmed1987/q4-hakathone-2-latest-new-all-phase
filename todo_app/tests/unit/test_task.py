import pytest
import sys
import os
import inspect

# Get the current file's directory and add the parent directory to the path
current_dir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parent_dir = os.path.dirname(os.path.dirname(current_dir))
sys.path.insert(0, parent_dir)

from datetime import datetime
from todo_app.models.task import Task


class TestTask:
    """
    Unit tests for the Task class.
    """

    def test_task_creation_valid(self):
        """Test creating a valid task with all parameters."""
        task = Task(id=1, title="Test Task", description="Test Description", completed=True)

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is True
        assert isinstance(task.created_at, datetime)

    def test_task_creation_minimal_params(self):
        """Test creating a task with minimal parameters."""
        task = Task(id=1, title="Test Task")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_title_validation_success(self):
        """Test title validation with valid inputs."""
        # Test minimum length
        task = Task(id=1, title="A")
        assert task.title == "A"

        # Test maximum length
        long_title = "A" * 200
        task = Task(id=1, title=long_title)
        assert task.title == long_title

    def test_title_validation_failure_short(self):
        """Test title validation fails for titles that are too short."""
        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            Task(id=1, title="")

    def test_title_validation_failure_long(self):
        """Test title validation fails for titles that are too long."""
        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            Task(id=1, title="A" * 201)

    def test_title_validation_non_string(self):
        """Test title validation fails for non-string input."""
        with pytest.raises(ValueError, match="Title must be a string"):
            Task(id=1, title=123)

    def test_description_validation_success(self):
        """Test description validation with valid inputs."""
        # Test empty description (valid)
        task = Task(id=1, title="Test", description="")
        assert task.description == ""

        # Test maximum length
        long_desc = "A" * 500
        task = Task(id=1, title="Test", description=long_desc)
        assert task.description == long_desc

    def test_description_validation_failure_long(self):
        """Test description validation fails for descriptions that are too long."""
        with pytest.raises(ValueError, match="Description must be between 0 and 500 characters"):
            Task(id=1, title="Test", description="A" * 501)

    def test_description_validation_non_string(self):
        """Test description validation fails for non-string input."""
        with pytest.raises(ValueError, match="Description must be a string"):
            Task(id=1, title="Test", description=123)

    def test_task_str_representation(self):
        """Test the string representation of a task."""
        task = Task(id=1, title="Test Task", completed=True)
        str_repr = str(task)

        assert "ID: 1" in str_repr
        assert "Title: Test Task" in str_repr
        assert "Status: ✓" in str_repr  # ✓ for completed

    def test_task_str_representation_incomplete(self):
        """Test the string representation of an incomplete task."""
        task = Task(id=1, title="Test Task", completed=False)
        str_repr = str(task)

        assert "Status: ○" in str_repr  # ○ for incomplete

    def test_task_repr_representation(self):
        """Test the developer representation of a task."""
        task = Task(id=1, title="Test Task", description="A longer description", completed=True)
        repr_str = repr(task)

        assert "Task(id=1" in repr_str
        assert "title='Test Task'" in repr_str
        assert "description='A longer desc..." in repr_str  # Shortened
        assert "completed=True" in repr_str