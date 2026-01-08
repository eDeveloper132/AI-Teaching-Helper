---
id: 037
title: fix duplicate key error in curriculum generation
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: none
user: SG
command: fix DuplicateKeyError
labels: ["bug-fix", "mongodb"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/routes/curriculum.py
tests: []
---

## Prompt

pymongo.errors.DuplicateKeyError: E11000 duplicate key error collection: eduloop.curriculums index: _id_ dup key: { _id: null }

## Response snapshot

Fixed a `DuplicateKeyError` in the curriculum generation route. The error occurred because the `CurriculumSchema` was including `_id: null` in the dumped dictionary, which MongoDB treated as a literal duplicate key if more than one curriculum was created. Added logic to pop the `_id` field if it is `None` before insertion, allowing MongoDB to correctly auto-generate unique `ObjectIds`.

## Outcome

- ✅ Impact: Users can now generate multiple curriculums without database conflicts.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/routes/curriculum.py
- 🔁 Next prompts: none
- 🧠 Reflection: Pydantic models with optional `_id` fields often include `null` in the output when using `model_dump`. Always ensure `_id` is excluded or popped before `insert_one` if you want MongoDB to manage ID generation.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
