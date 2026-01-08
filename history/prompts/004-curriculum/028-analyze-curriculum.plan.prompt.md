---
id: 028
title: analyze curriculum generation artifacts for consistency
stage: plan
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: 004-curriculum
user: SG
command: /sp.analyze
labels: ["consistency", "quality-check", "curriculum"]
links:
  spec: specs/004-curriculum/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-curriculum/spec.md
  - specs/004-curriculum/plan.md
  - specs/004-curriculum/tasks.md
tests: []
---

## Prompt

/sp.analyze

## Response snapshot

Performed consistency analysis for the `004-curriculum` feature. Found a CRITICAL constitution mismatch regarding the database (SQLite vs MongoDB), a HIGH coverage gap for the difficulty selection logic in tasks, and a MEDIUM underspecification of US3 acceptance criteria.

## Outcome

- ✅ Impact: Highlighted that while the UI tasks exist for difficulty selection, the actual AI logic task was missing.
- 🧪 Tests: n/a
- 📁 Files: n/a
- 🔁 Next prompts: /sp.constitution, /sp.tasks (refinement)
- 🧠 Reflection: The "Depth Selection" user story was the weakest part of the initial task breakdown, only focusing on the UI component and skipping the prompt engineering requirement.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
