# Data Model: Phase 1 - Console Todo Application

**Feature**: Console-based Todo application with in-memory storage
**Date**: 2026-01-16
**Status**: Completed

## Overview
This document defines the data model for the Phase 1 Python console Todo application. The model implements all requirements from the feature specification in `@specs/001-phase-1-todo/spec.md`.

## Task Entity

### Attributes

| Attribute | Type | Required | Constraints | Description |
|-----------|------|----------|-------------|-------------|
| id | Integer | Yes | Auto-increment, unique | Unique identifier for each task |
| title | String | Yes | 1-200 characters | Brief description of the task |
| description | String | No | 0-500 characters | Detailed information about the task (optional) |
| completed | Boolean | Yes | Default: False | Completion status of the task |
| created_at | DateTime | Yes | Auto-generated | Timestamp when the task was created |

### Relationships
- No relationships with other entities (standalone entity)

### State Transitions
- `completed` attribute can transition from `False` to `True` (mark complete)
- `completed` attribute can transition from `True` to `False` (mark incomplete)

## Task Validation Rules

### Title Validation
- Must be between 1 and 200 characters inclusive
- Cannot be empty or contain only whitespace
- Accepts any Unicode characters
- Case-sensitive

### Description Validation
- Optional field, can be empty or None
- If provided, must be between 0 and 500 characters inclusive
- Accepts any Unicode characters
- Case-sensitive

### ID Validation
- Auto-generated using incrementing integers
- Starts at 1 and increments for each new task
- Unique across all tasks in the system
- Cannot be modified after creation

### Completed Status Validation
- Boolean value only (True or False)
- Defaults to False when creating a new task
- Can be toggled between True and False

## Data Storage Structure

### In-Memory Storage
The application uses Python's built-in data structures for in-memory storage:

```python
# Primary storage
tasks: List[Task] = []

# For efficient lookup by ID
task_lookup: Dict[int, Task] = {}
```

### Storage Operations
- **Add**: Append to the tasks list and add to lookup dictionary
- **Retrieve**: Access by index or lookup by ID
- **Update**: Modify the existing object in-place
- **Delete**: Remove from both list and dictionary

## Task Lifecycle

### Creation
1. User provides title (and optionally description)
2. System validates the input according to rules above
3. System assigns next available ID
4. System generates current timestamp
5. System sets completed status to False
6. Task object is created and stored

### Reading
1. User requests to list tasks
2. System returns all tasks in storage
3. Optionally filter by completion status

### Updating
1. User specifies task ID and fields to update
2. System validates any new input values
3. System updates the specified fields on the existing object
4. System preserves ID and creation timestamp

### Deletion
1. User specifies task ID to delete
2. System removes the task from storage
3. System updates lookup structure
4. Future operations on this ID will fail

## Sample Data Representation

### Python Class Definition
```python
class Task:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        # Validation occurs in constructor
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
```

### Example Task Object
```python
task = Task(
    id=1,
    title="Buy groceries",
    description="Milk, bread, eggs, and fruit",
    completed=False,
    created_at=datetime(2026, 1, 16, 10, 30, 0)
)
```

## Validation Implementation

### Error Handling
- Invalid title length: Raises ValueError with descriptive message
- Empty title: Raises ValueError with descriptive message
- Invalid description length: Raises ValueError with descriptive message
- Invalid ID: Raises ValueError if duplicate ID detected

### Validation Methods
- Input validation at entry points (UI layer)
- Model validation in Task constructor
- Service validation in TaskManager methods

## Constraints Summary

### Business Constraints
- Each task must have a unique ID
- Title is required and must be 1-200 characters
- Description is optional and can be 0-500 characters
- All tasks begin with completed=False
- Creation timestamp is automatically set

### Technical Constraints
- Data stored only in memory (no persistence)
- No external dependencies for data storage
- Thread-safe access if needed in future phases
- Efficient lookup by ID (O(1) access time)

## Performance Characteristics

### Memory Usage
- Each Task object stores minimal metadata
- Storage scales linearly with number of tasks
- Estimated ~1KB per task with average content

### Access Times
- Create: O(1) - constant time
- Read all: O(n) - proportional to number of tasks
- Read by ID: O(1) - constant time with hash lookup
- Update: O(1) - constant time
- Delete: O(1) - constant time with hash lookup

## Compliance with Requirements

### From FR-001: System MUST allow users to create tasks with a required title (1-200 characters)
✅ Implemented: Title validation in Task constructor

### From FR-002: System MUST assign each task a unique integer ID that auto-increments
✅ Implemented: Auto-incrementing ID in TaskManager service

### From FR-003: System MUST allow users to add an optional description to tasks (max 500 characters)
✅ Implemented: Description validation in Task constructor

### From FR-004: System MUST track completion status for each task (boolean, defaults to false)
✅ Implemented: Completed field with default value

### From FR-005: System MUST record a timestamp when each task is created
✅ Implemented: created_at field with automatic population

### From FR-010: System MUST validate task titles to ensure they are 1-200 characters
✅ Implemented: Title validation in Task constructor

### From FR-011: System MUST validate task descriptions to ensure they are 0-500 characters
✅ Implemented: Description validation in Task constructor