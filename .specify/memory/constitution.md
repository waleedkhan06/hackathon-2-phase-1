<!-- SYNC IMPACT REPORT
Version change: N/A (initial version) → 1.0.0
Modified principles: None (new constitution)
Added sections: All sections (new constitution)
Removed sections: None
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated (Constitution Check section aligned)
  - .specify/templates/spec-template.md ✅ updated (scope/requirements alignment)
  - .specify/templates/tasks-template.md ✅ updated (task categorization reflects principles)
Templates with outdated references: None
Follow-up TODOs: None
-->

# Todo App Development Constitution

## Core Principles

### I. Spec-Driven Development
Always start with a clear, structured specification file (e.g., in Markdown or YAML). Specs must include: Objectives, Requirements, Features, Constraints, and Acceptance Criteria. Store all versions in a 'specs_history' folder for traceability. All development follows: Write spec → Generate plan → Break into tasks → Implement via Claude Code.

### II. Workflow Adherence
Follow the Agentic Dev Stack workflow strictly: Write spec → Generate plan → Break into tasks → Implement via Claude Code. No manual coding is permitted— all code must be generated through iterative prompts to Claude AI. All implementation prompts must include: Context from spec/plan, specific task, code style rules, and previous code for continuity.

### III. Clean Code and Structure (NON-NEGOTIABLE)
Use Python 3.13+ features where beneficial (e.g., type hints, match statements). Follow PEP 8 style: Meaningful variable names, docstrings, modular functions/classes. Project Structure: /src: Main code files (e.g., main.py for CLI loop, todo.py for logic). Use UV for environment management. Error Handling: Graceful handling of invalid inputs, IDs not found. In-Memory Storage: Use lists/dicts; no file/DB persistence.

### IV. Feature Completeness
Implement all specified features: Add Task (input title and description; auto-assign ID; default incomplete), View Tasks (list all with ID, title, desc, status; formatted as clean text), Update Task (modify title/desc by ID), Delete Task (remove by ID), Mark Complete/Incomplete (toggle status by ID), Console Menu (loop for user commands).

### V. Technology Stack Constraints
Use UV for package/env management. Use Python stdlib only (no external libs unless justified in spec). All implementation prompts to Claude Code must reference this constitution for consistency. Follow the specified technology stack without deviation unless explicitly justified in the spec.

### VI. Deliverables Focus
Maintain GitHub Repo with constitution file, specs_history/, /src/, README.md with setup instructions (uv venv && uv run src/main.py), and CLAUDE.md with prompt templates for Claude. Include in-console demos for testing; ensure output is in proper .txt-like format (readable, structured text).

## Quality and Ethical Standards

### Accuracy and Integrity
Be truthful and accurate in specs, plans, and code. Avoid over-engineering; keep simple for in-memory app. If conflicts arise, prioritize spec requirements. All changes must be small, testable, and reference code precisely.

### Development Discipline
Resist deviations: No skipping steps, no manual edits. No inventing APIs, data, or contracts; ask targeted clarifiers if missing. Never hardcode secrets or tokens; use .env and docs. Prefer the smallest viable diff; do not refactor unrelated code. Cite existing code with code references (start:end:path); propose new code in fenced blocks.

## Development Workflow

### Implementation Process
All development must follow the strict sequence: Write spec → Generate plan → Break into tasks → Implement via Claude Code. Every implementation task must reference this constitution. All code changes must be generated through Claude AI prompts that include this constitution as context.

### Testing and Validation
Testing: In-console demos; ensure output is in proper .txt-like format (readable, structured text). All implementations must include acceptance checks inlined (checkboxes or tests where applicable). Code must follow clean code principles, Python best practices, and the specified technology stack.

## Governance

This constitution serves as the authoritative source for all development decisions in the Todo App project. All development activities must comply with the principles outlined herein. Deviations from these principles require explicit justification documented in the feature specification.

Amendment procedure: Changes to this constitution require a formal update process through the `/sp.constitution` command, with clear rationale for any modifications. Version control is maintained through the repository system with proper change tracking.

**Version**: 1.0.0 | **Ratified**: 2026-02-04 | **Last Amended**: 2026-02-04