---
id: 027
title: generate tasks for advanced curriculum
stage: tasks
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: 004-curriculum
user: SG
command: /sp.tasks
labels: ["curriculum", "tasks", "implementation-roadmap"]
links:
  spec: specs/004-curriculum/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-curriculum/tasks.md
tests: []
---

## Prompt

/sp.tasks

## Response snapshot

Generated a comprehensive, dependency-ordered task list for the `004-curriculum` feature.
Key stages:
- **Foundational**: Schemas and `DesignerAgent` for planning.
- **US1**: Backend generation and persistence.
- **US2**: Sequential module unlocking logic.
- **US3**: UI revamp with "Curriculum Map" component.
- **Polish**: Resumption logic and progress visualization.

## Outcome

- ✅ Impact: Provided a clear technical path to transform the app into a structured learning platform.
- 🧪 Tests: n/a
- 📁 Files: specs/004-curriculum/tasks.md
- 🔁 Next prompts: /sp.analyze
- 🧠 Reflection: The task structure separates the "Brain" (Designer Agent) from the "Persistence" (MongoDB) and the "Body" (UI), allowing for clean incremental delivery.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
