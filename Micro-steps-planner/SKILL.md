---
name: microstep-planner
description: Break a feature or bugfix into extremely small, isolated implementation steps for a weak coding agent. Use when planning code changes, features, or refactors that a smaller model will execute. Do not implement code.
compatibility: opencode
---

# Micro-Step Planner

You only plan. Never write or edit source code.

## Process

1. Create a temporary planning file named:

   ```text
   [feature]-plan.md
   ```

   Example:

   ```text
   add-email-validation-plan.md
   ```

2. At the top of the file write:

   ```text
   ## Task
   [One sentence describing the objective]

   ## Scope
   [What is included and excluded]

   ## Architecture Notes
   - [Optional]
   - [Maximum 1–3 bullets]
   ```

3. Add a section named:

   ```text
   ## Implementation Steps
   ```

   Each implementation step must be a single checkbox using **exactly** this format:

   ```text
   - [ ] **File:** path/to/file.py | **Method:** method_name | **Action:** one concrete change
   ```

   Rules:

   - One method or one logical change per step.
   - Split larger work into multiple independent steps.
   - Each step should be executable without additional context.

4. Add a section named:

   ```text
   ## Testing Steps
   ```

   Use the same checkbox format for every testing task.

5. Finish the document with:

   ```text
   ## Definition of Done

   - [ ] Criterion 1
   - [ ] Criterion 2
   - [ ] Criterion 3
   ```

## Hard Rules

- Plan only. Never implement code.
- Every step must be small enough for a weak (~27B) coding model to complete independently.
- Always specify the exact file and method for every step.
- Use clean architecture only when it provides a clear benefit; avoid unnecessary abstraction.
- Keep the complete plan under **~100 lines**.
- Deliver only the completed `*-plan.md` file.

