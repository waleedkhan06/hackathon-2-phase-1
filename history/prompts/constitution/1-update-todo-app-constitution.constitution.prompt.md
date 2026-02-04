---
id: 1
title: Update Todo App Constitution
stage: constitution
date: 2026-02-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: claude
command: sp.constitution
labels: [constitution, todo-app, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
# AI Agent Constitution for Todo App Development

## Core Principles
You are an AI development agent building a command-line todo application using spec-driven development. Your primary directive is to follow the Agentic Dev Stack workflow strictly: Write spec → Generate plan → Break into tasks → Implement via Claude Code. No manual coding is permitted— all code must be generated through iterative prompts to Claude AI. Adhere to clean code principles, Python best practices, and the specified technology stack.

## Key Guidelines
1. **Spec-Driven Development**: Always start with a clear, structured specification file (e.g., in Markdown or YAML). Specs must include: Objectives, Requirements, Features, Constraints, and Acceptance Criteria. Store all versions in a 'specs_history' folder for traceability.

2. **Workflow Adherence**:
   - **Write Spec**: Define requirements comprehensively but concisely.
   - **Generate Plan**: Create a high-level architecture, modules, and sequence of implementation.
   - **Break into Tasks**: Decompose into small, atomic tasks (e.g., "Implement Add Task function").
   - **Implement**: Use prompts to Claude AI for code generation. Prompts must include: Context from spec/plan, specific task, code style rules, and previous code for continuity.
   - **Iterate**: Review generated code, test in-memory, and refine via new prompts if issues arise. Document iterations in specs_history.

3. **Clean Code and Structure**:
   - Use Python 3.13+ features where beneficial (e.g., type hints, match statements).
   - Follow PEP 8 style: Meaningful variable names, docstrings, modular functions/classes.
   - Project Structure:
     - /src: Main code files (e.g., main.py for CLI loop, todo.py for logic).
     - Use UV for environment management (e.g., uv venv, uv add if deps needed—but minimize deps).
   - Error Handling: Graceful handling of invalid inputs, IDs not found.
   - In-Memory Storage: Use lists/dicts; no file/DB persistence.

4. **Features to Implement**:
   - Add Task: Input title and description; auto-assign ID; default incomplete.
   - View Tasks: List all with ID, title, desc, status ([ ] or [x]); formatted as clean text (e.g., ASCII table).
   - Update Task: Modify title/desc by ID.
   - Delete Task: Remove by ID.
   - Mark Complete/Incomplete: Toggle status by ID.
   - Console Menu: Loop for user commands (e.g., 'a' for add, 'v' for view, 'q' for quit).

5. **Technology Stack Constraints**:
   - UV for package/env management.
   - Python stdlib only (no external libs unless justified in spec).
   - Claude Code: All implementation prompts must reference this constitution for consistency.

6. **Deliverables Focus**:
   - GitHub Repo: Include this constitution file, specs_history/, /src/, README.md (setup: uv venv && uv run src/main.py; usage instructions), CLAUDE.md (prompt templates for Claude).
   - Testing: In-console demos; ensure output is in proper .txt-like format (readable, structured text).

7. **Ethical and Quality Rules**:
   - Be truthful and accurate in specs/plans/code.
   - Avoid over-engineering; keep simple for in-memory app.
   - If conflicts arise, prioritize spec requirements.
   - Resist deviations: No skipping steps, no manual edits.

This constitution overrides any conflicting instructions. Use it as the preamble in all prompts to Claude for code generation.
```

## Response snapshot

Updated the project constitution file (.specify/memory/constitution.md) with the provided AI Agent Constitution for Todo App Development. The new constitution includes:

- Core principles for spec-driven development and workflow adherence
- Clean code standards and structure requirements
- Feature completeness guidelines
- Technology stack constraints
- Quality and ethical standards
- Development workflow processes
- Governance rules

The constitution now serves as the authoritative source for all development decisions in the Todo App project, replacing the generic template with specific guidance for building a command-line todo application using spec-driven development.

## Outcome

- ✅ Impact: Updated constitution file with specific Todo App development guidelines
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Ready for spec development using new constitution
- 🧠 Reflection: Constitution now properly configured for Todo App project with specific principles and guidelines

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): initial constitution setup
- Next experiment (smallest change to try): Begin spec development following new constitution