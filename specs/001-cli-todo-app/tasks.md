---
description: "Task list for Command-Line Todo Application"
---

# Tasks: Command-Line Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Create src directory structure: src/, src/models/, src/utils/
- [X] T003 [P] Create initial .gitignore file with Python patterns

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data model in src/models/task.py with id, title, description, status fields
- [X] T005 Create TodoManager class in src/todo_manager.py with in-memory storage structure
- [X] T006 Create input validation utilities in src/utils/validators.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks and view them in a formatted display with menu-driven console interface

**Independent Test**: Can be fully tested by adding tasks and viewing them in a console environment, delivering the basic functionality of a todo application.

### Implementation for User Story 1

- [X] T007 [P] [US1] Implement add_task function in src/todo_manager.py with title/description validation
- [X] T008 [P] [US1] Implement view_all_tasks function in src/todo_manager.py returning formatted task list
- [X] T009 [US1] Implement basic CLI menu loop in src/main.py with add/view options
- [X] T010 [US1] Add formatted output for task display with [ ]/[x] status indicators
- [X] T011 [US1] Connect CLI menu to TodoManager functions for add/view operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Allow users to modify existing tasks or remove them from their list when they're no longer needed.

**Independent Test**: Can be fully tested by adding tasks, modifying their content, and deleting them, delivering complete CRUD functionality for task management.

### Implementation for User Story 2

- [X] T012 [P] [US2] Implement update_task function in src/todo_manager.py with ID validation
- [X] T013 [P] [US2] Implement delete_task function in src/todo_manager.py with ID validation
- [X] T014 [US2] Add update/delete options to CLI menu in src/main.py
- [X] T015 [US2] Connect CLI menu to TodoManager functions for update/delete operations
- [X] T016 [US2] Add validation for task existence before update/delete operations

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P3)

**Goal**: Allow users to track their progress by marking tasks as complete or reverting them to incomplete as needed.

**Independent Test**: Can be fully tested by marking tasks as complete/incomplete and verifying status changes persist, delivering the core functionality for tracking task completion.

### Implementation for User Story 3

- [X] T017 [P] [US3] Implement mark_task_status function in src/todo_manager.py with ID and status validation
- [X] T018 [US3] Add mark complete/incomplete options to CLI menu in src/main.py
- [X] T019 [US3] Connect CLI menu to TodoManager functions for status operations
- [X] T020 [US3] Add toggle functionality between complete and incomplete states

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T021 [P] Add graceful error handling for invalid inputs in src/main.py
- [X] T022 [P] Add validation for empty task lists in view function
- [X] T023 Add quit option to CLI menu and clean exit functionality
- [X] T024 [P] Add type hints throughout all modules following PEP 484
- [X] T025 Add docstrings to all public functions and classes
- [X] T026 Implement edge case handling for invalid task IDs, menu selections
- [X] T027 [P] Create README.md with setup and usage instructions
- [X] T028 Create CLAUDE.md with prompt templates for Claude Code
- [X] T029 Run quickstart validation to ensure all success criteria met

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before CLI interface
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Tasks within each user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members after foundational phase

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify all functional requirements from spec are met
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence