# Implementation Plan: Phase 1 - Console Todo Application

**Branch**: `001-phase-1-todo` | **Date**: 2026-01-16 | **Spec**: [link to spec.md]
**Input**: Feature specification from `/specs/001-phase-1-todo/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a Python console-based Todo application that runs in memory without persistent storage. The application will provide core CRUD operations for tasks including creating, listing, updating, and deleting tasks with validation for titles and descriptions. The interface will be menu-driven with intuitive console prompts.

## Technical Context

**Language/Version**: Python 3.8+ (console application)
**Primary Dependencies**: Built-in Python libraries only (datetime for timestamps)
**Storage**: In-memory data structures only - no persistent storage
**Testing**: pytest for unit testing
**Target Platform**: Cross-platform (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Sub-second response time for all operations
**Constraints**: <200ms for all user interactions, <50MB memory usage, console-only interface
**Scale/Scope**: Single user, up to 1000 tasks in memory simultaneously

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Spec-Driven Development Only: ✓ Verified - following spec from @specs/001-phase-1-todo/spec.md
- Zero Manual Coding: ✓ Will use Claude Code to generate all implementation based on this plan
- Progressive Evolution: ✓ This is Phase 1 of the evolution roadmap
- Cloud-Native First: N/A for console application
- Security by Design: N/A for single-user console application without network access
- Deterministic Builds: ✓ Will ensure reproducible builds through spec-driven approach

## Phase 0: Research & Analysis

### Research Tasks
1. **Task Model Design**: Resolved - Using Python class with validation
2. **Console UI Patterns**: Resolved - Menu-driven interface with numbered options
3. **Input Validation**: Resolved - Validation at both input and model layers
4. **Memory Management**: Resolved - Python list with dictionary lookup by ID

### Expected Outcomes
- ✅ Task data model with proper validation (documented in data-model.md)
- ✅ Console menu navigation pattern (documented in quickstart.md)
- ✅ Input validation strategies (documented in contracts/)
- ✅ In-memory storage implementation approach (documented in data-model.md)

## Phase 1: Design & Architecture

### Module 1: Task Model
- **Purpose**: Define the Task entity with validation rules
- **Dependencies**: None
- **Tasks**:
  - ✅ Create Task class with id, title, description, completed, created_at
  - ✅ Implement validation for title (1-200 chars)
  - ✅ Implement validation for description (0-500 chars)
  - ✅ Add auto-generation of ID and timestamp
- **Success Criteria**: ✅ Task objects can be created with proper validation (documented in data-model.md)

### Module 2: Task Manager Service
- **Purpose**: Handle in-memory storage and CRUD operations
- **Dependencies**: Task Model
- **Tasks**:
  - ✅ Implement in-memory storage using Python list/dict
  - ✅ Create add_task method
  - ✅ Create get_all_tasks method
  - ✅ Create update_task method (status and description)
  - ✅ Create delete_task method
  - ✅ Add error handling for invalid IDs
- **Success Criteria**: ✅ All CRUD operations work correctly in memory (documented in contracts/)

### Module 3: Console Interface
- **Purpose**: Provide user-friendly menu system
- **Dependencies**: Task Manager Service
- **Tasks**:
  - ✅ Implement main menu loop with Add/List/Update/Delete/Exit options
  - ✅ Create input handlers for each menu option
  - ✅ Add error handling for invalid inputs
  - ✅ Display tasks with proper formatting
- **Success Criteria**: ✅ Intuitive console interface with all menu options working (documented in quickstart.md)

### Module 4: Input Validation
- **Purpose**: Validate all user inputs according to spec
- **Dependencies**: All other modules
- **Tasks**:
  - ✅ Validate task title length (1-200 chars)
  - ✅ Validate task description length (0-500 chars)
  - ✅ Validate task IDs exist before operations
  - ✅ Provide clear error messages
- **Success Criteria**: ✅ All validation requirements from spec are enforced (documented in contracts/)

## Phase 2: Implementation Sequence

1. **Step 1**: Implement Task model with validation
2. **Step 2**: Implement TaskManager service with in-memory storage
3. **Step 3**: Implement console interface with menu system
4. **Step 4**: Add comprehensive input validation
5. **Step 5**: Integrate all components and test

## Testing Strategy

### Unit Tests
- Test Task model validation
- Test TaskManager CRUD operations
- Test individual CLI functions

### Integration Tests
- End-to-end user flows
- Menu navigation scenarios
- Error handling scenarios

### Validation Tests
- Boundary value testing for character limits
- Invalid input handling
- Edge cases from spec

## Deliverables

1. **Functional Console Application**: Complete todo app with all CRUD operations
2. **Unit Tests**: Coverage for all core functionality (>80%)
3. **Documentation**: Quickstart guide for running the application
4. **Data Model**: Clear definition of Task entity
5. **Contracts**: Specifications for all interfaces

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-1-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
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

**Structure Decision**: Single project structure selected for console application. The application follows a layered architecture with models for data representation, services for business logic, and CLI layer for user interaction.

## Phase 0: Research & Analysis

### Research Tasks
1. **Task Model Design**: Research optimal Python class structure for Task entity with validation
2. **Console UI Patterns**: Research best practices for Python console applications with menu systems
3. **Input Validation**: Research effective validation techniques for console applications
4. **Memory Management**: Research in-memory storage patterns in Python using lists/dictionaries

### Expected Outcomes
- Task data model with proper validation
- Console menu navigation pattern
- Input validation strategies
- In-memory storage implementation approach

## Phase 1: Design & Architecture

### Module 1: Task Model
- **Purpose**: Define the Task entity with validation rules
- **Dependencies**: None
- **Tasks**:
  - Create Task class with id, title, description, completed, created_at
  - Implement validation for title (1-200 chars)
  - Implement validation for description (0-500 chars)
  - Add auto-generation of ID and timestamp
- **Success Criteria**: Task objects can be created with proper validation

### Module 2: Task Manager Service
- **Purpose**: Handle in-memory storage and CRUD operations
- **Dependencies**: Task Model
- **Tasks**:
  - Implement in-memory storage using Python list/dict
  - Create add_task method
  - Create get_all_tasks method
  - Create update_task method (status and description)
  - Create delete_task method
  - Add error handling for invalid IDs
- **Success Criteria**: All CRUD operations work correctly in memory

### Module 3: Console Interface
- **Purpose**: Provide user-friendly menu system
- **Dependencies**: Task Manager Service
- **Tasks**:
  - Implement main menu loop with Add/List/Update/Delete/Exit options
  - Create input handlers for each menu option
  - Add error handling for invalid inputs
  - Display tasks with proper formatting
- **Success Criteria**: Intuitive console interface with all menu options working

### Module 4: Input Validation
- **Purpose**: Validate all user inputs according to spec
- **Dependencies**: All other modules
- **Tasks**:
  - Validate task title length (1-200 chars)
  - Validate task description length (0-500 chars)
  - Validate task IDs exist before operations
  - Provide clear error messages
- **Success Criteria**: All validation requirements from spec are enforced

## Phase 2: Implementation Sequence

1. **Step 1**: Implement Task model with validation
2. **Step 2**: Implement TaskManager service with in-memory storage
3. **Step 3**: Implement console interface with menu system
4. **Step 4**: Add comprehensive input validation
5. **Step 5**: Integrate all components and test

## Testing Strategy

### Unit Tests
- Test Task model validation
- Test TaskManager CRUD operations
- Test individual CLI functions

### Integration Tests
- End-to-end user flows
- Menu navigation scenarios
- Error handling scenarios

### Validation Tests
- Boundary value testing for character limits
- Invalid input handling
- Edge cases from spec

## Deliverables

1. **Functional Console Application**: Complete todo app with all CRUD operations
2. **Unit Tests**: Coverage for all core functionality (>80%)
3. **Documentation**: Quickstart guide for running the application
4. **Data Model**: Clear definition of Task entity
5. **Contracts**: Specifications for all interfaces

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
