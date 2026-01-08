---
id: 036
title: fix invalid objectid crash in curriculum routes
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: none
user: SG
command: fix InvalidId crash
labels: ["bug-fix", "mongodb", "resilience"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/models/mongo.py
  - app/routes/learn_routes.py
  - app/static/js/app.js
tests: []
---

## Prompt

bson.errors.InvalidId: 'None' is not a valid ObjectId, it must be a 12-byte input or a 24-character hex string
(Traceback showing crash in find_curriculum_by_id)

## Response snapshot

Fixed a 500 error caused by `bson.errors.InvalidId` when the frontend requested a curriculum with an ID of `"None"`. Hardened `find_curriculum_by_id` and `update_module_status` in `app/models/mongo.py` to gracefully handle invalid IDs by returning `None`. Updated the frontend `refreshCurriculum` to validate the curriculum ID before making an API call and improved backend logging to safely handle missing update results.

## Outcome

- ✅ Impact: Prevented application crashes when invalid IDs are passed to curriculum routes. Improved system resilience and debugging visibility.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/models/mongo.py, app/routes/learn_routes.py, app/static/js/app.js
- 🔁 Next prompts: none
- 🧠 Reflection: Backend routes should never trust input IDs to be valid ObjectIds. Always wrap `ObjectId()` calls in try/except or use validation helpers to avoid 500 errors.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
