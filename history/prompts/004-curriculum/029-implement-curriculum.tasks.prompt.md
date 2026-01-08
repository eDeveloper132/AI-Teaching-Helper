---
id: 029
title: implement advanced curriculum generation
stage: tasks
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: 004-curriculum
user: SG
command: /sp.implement
labels: ["curriculum", "agent-designer", "structured-output"]
links:
  spec: specs/004-curriculum/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - app/agents/designer.py
  - app/schemas/curriculum.py
  - app/routes/curriculum.py
  - app/routes/learn_routes.py
  - app/models/mongo.py
  - app/static/index.html
  - app/static/js/app.js
  - tests/unit/test_designer.py
  - tests/integration/test_curriculum_api.py
  - tests/integration/test_curriculum_unlock.py
tests:
  - tests/unit/test_designer.py
  - tests/integration/test_curriculum_api.py
  - tests/integration/test_curriculum_unlock.py
---

## Prompt

Execute the implementation plan for feature 004-curriculum.

## Response snapshot

Successfully implemented the Multi-Module Adaptive Curriculum feature.
Key components delivered:
- **Designer Agent**: A new AI agent that breaks high-level topics into a 3-5 module learning path.
- **Persistence**: MongoDB storage for curricula with per-module status tracking (locked/unlocked/completed).
- **Progressive Unlocking**: Logic in the submission loop that unlocks the next module only after passing the current module's quiz.
- **UI Revamp**: A new Curriculum Map view with a progress bar and difficulty selection.
- **Resumption**: Users automatically return to their latest curriculum upon logging in.

## Outcome

- ✅ Impact: Strategic shift from one-off lessons to a structured, persistent learning experience.
- 🧪 Tests: 3 tests (unit and integration) passed.
- 📁 Files: Added designer agent, curriculum schema, curriculum routes. Updated learning routes and frontend.
- 🔁 Next prompts: none
- 🧠 Reflection: Indentation issues in route handlers were caught during integration testing. Using module-level imports for database helpers improved testability.

## Evaluation notes (flywheel)

- Failure modes observed: Indentation error in `submit` route; Pydantic validation errors in test data.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
