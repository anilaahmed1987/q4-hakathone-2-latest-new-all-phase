import pytest
import sys
import os
import inspect

# Get the current file's directory and add the parent directory to the path
current_dir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parent_dir = os.path.dirname(os.path.dirname(current_dir))
sys.path.insert(0, parent_dir)

from todo_app.models.task import Task
from todo_app.services.task_manager import TaskManager


class TestTaskManager:
    """
    Unit tests for the TaskManager class.
    """

    def test_initialization(self):
        """Test TaskManager initializes with empty storage."""
        tm = TaskManager()

        assert len(tm.get_all_tasks()) == 0
        assert tm._next_id == 1

    def test_add_task_basic(self):
        """Test adding a basic task."""
        tm = TaskManager()
        task = tm.add_task("Test Title")

        assert len(tm.get_all_tasks()) == 1
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.completed is False

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        tm = TaskManager()
        task = tm.add_task("Test Title", "Test Description")

        assert len(tm.get_all_tasks()) == 1
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"

    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tm = TaskManager()
        tasks = tm.get_all_tasks()

        assert len(tasks) == 0

    def test_get_all_tasks_multiple(self):
        """Test getting all tasks when multiple exist."""
        tm = TaskManager()
        tm.add_task("Task 1")
        tm.add_task("Task 2")
        tm.add_task("Task 3")

        tasks = tm.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_get_task_by_id_success(self):
        """Test getting a task by its ID."""
        tm = TaskManager()
        added_task = tm.add_task("Test Task")

        retrieved_task = tm.get_task_by_id(added_task.id)

        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_task_by_id_failure(self):
        """Test getting a task that doesn't exist."""
        tm = TaskManager()

        with pytest.raises(KeyError, match="No task found with ID: 999"):
            tm.get_task_by_id(999)

    def test_update_task_status_complete(self):
        """Test updating a task's completion status to complete."""
        tm = TaskManager()
        task = tm.add_task("Test Task")

        assert task.completed is False

        updated_task = tm.update_task_status(task.id, True)

        assert updated_task.completed is True
        # Verify the change is reflected in the stored task
        retrieved_task = tm.get_task_by_id(task.id)
        assert retrieved_task.completed is True

    def test_update_task_status_incomplete(self):
        """Test updating a task's completion status to incomplete."""
        tm = TaskManager()
        task = tm.add_task("Test Task", completed=True)

        assert task.completed is True

        updated_task = tm.update_task_status(task.id, False)

        assert updated_task.completed is False
        # Verify the change is reflected in the stored task
        retrieved_task = tm.get_task_by_id(task.id)
        assert retrieved_task.completed is False

    def test_update_task_status_invalid_id(self):
        """Test updating status for a non-existent task."""
        tm = TaskManager()

        with pytest.raises(KeyError, match="No task found with ID: 999"):
            tm.update_task_status(999, True)

    def test_update_task_description(self):
        """Test updating a task's description."""
        tm = TaskManager()
        task = tm.add_task("Test Task", "Old Description")

        assert task.description == "Old Description"

        updated_task = tm.update_task_description(task.id, "New Description")

        assert updated_task.description == "New Description"
        # Verify the change is reflected in the stored task
        retrieved_task = tm.get_task_by_id(task.id)
        assert retrieved_task.description == "New Description"

    def test_update_task_description_validation(self):
        """Test updating description with validation."""
        tm = TaskManager()
        task = tm.add_task("Test Task")

        with pytest.raises(ValueError, match="Description must be between 0 and 500 characters"):
            tm.update_task_description(task.id, "A" * 501)

    def test_update_task_description_invalid_id(self):
        """Test updating description for a non-existent task."""
        tm = TaskManager()

        with pytest.raises(KeyError, match="No task found with ID: 999"):
            tm.update_task_description(999, "New Description")

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        tm = TaskManager()
        task = tm.add_task("Test Task")

        assert len(tm.get_all_tasks()) == 1

        result = tm.delete_task(task.id)

        assert result is True
        assert len(tm.get_all_tasks()) == 0

        # Verify the task can't be retrieved anymore
        with pytest.raises(KeyError):
            tm.get_task_by_id(task.id)

    def test_delete_task_invalid_id(self):
        """Test deleting a non-existent task."""
        tm = TaskManager()

        with pytest.raises(KeyError, match="No task found with ID: 999"):
            tm.delete_task(999)

    def test_get_next_id_auto_increment(self):
        """Test that get_next_id returns auto-incremented values."""
        tm = TaskManager()

        assert tm.get_next_id() == 1
        assert tm.get_next_id() == 2
        assert tm.get_next_id() == 3

    def test_task_ordering_after_operations(self):
        """Test that tasks are returned in proper order after various operations."""
        tm = TaskManager()
        task1 = tm.add_task("Task 1")
        task3 = tm.add_task("Task 3")
        task2 = tm.add_task("Task 2")

        # Add another task to make sure ordering is by ID, not insertion order
        tasks = tm.get_all_tasks()

        # Should be ordered by ID: 1, 2, 3
        assert tasks[0].id == task1.id
        assert tasks[1].id == task2.id
        assert tasks[2].id == task3.id

    def test_update_task_method_title_only(self):
        """Test updating a task with only the title."""
        tm = TaskManager()
        original_task = tm.add_task("Original Title", "Original Description")

        updated_task = tm.update_task(original_task.id, title="Updated Title")

        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed == original_task.completed  # Should remain unchanged

    def test_update_task_method_description_only(self):
        """Test updating a task with only the description."""
        tm = TaskManager()
        original_task = tm.add_task("Original Title", "Original Description")

        updated_task = tm.update_task(original_task.id, description="Updated Description")

        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "Updated Description"
        assert updated_task.completed == original_task.completed  # Should remain unchanged

    def test_update_task_method_completed_only(self):
        """Test updating a task with only the completed status."""
        tm = TaskManager()
        original_task = tm.add_task("Original Title", "Original Description")

        updated_task = tm.update_task(original_task.id, completed=True)

        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed is True

    def test_update_task_method_multiple_fields(self):
        """Test updating a task with multiple fields."""
        tm = TaskManager()
        original_task = tm.add_task("Original Title", "Original Description", completed=False)

        updated_task = tm.update_task(
            original_task.id,
            title="Updated Title",
            description="Updated Description",
            completed=True
        )

        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"
        assert updated_task.completed is True