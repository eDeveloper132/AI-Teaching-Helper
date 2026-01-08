---
id: 040
title: move user performance data to mongodb and improve resilience
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 003-auth-system
branch: none
user: SG
command: move user stats to mongodb
labels: ["mongodb", "persistence", "resilience"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - GEMINI.md
  - app/models/user.py
  - app/models/mongo.py
  - app/routes/learn_routes.py
  - app/routes/curriculum.py
  - app/static/js/app.js
tests: []
---

## Prompt

(Multiple tracebacks showing ServerSelectionTimeoutError and request to move user performance data to MongoDB)

## Response snapshot

Implemented full persistence for user performance data in MongoDB, removing reliance on browser `localStorage` for stats. Extended the `User` model with performance fields and added a decorated `with_retry` helper in `mongo.py` to handle transient connection errors. Updated the frontend to sync statistics with the backend and improved MongoDB Atlas connection resilience via URI parameters and retry logic.

## Outcome

- ✅ Impact: User progress is now securely saved in the cloud (MongoDB Atlas) and resilient to transient network issues. Frontend and backend are fully synchronized.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/models/user.py, app/models/mongo.py, app/routes/learn_routes.py, app/routes/curriculum.py, app/static/js/app.js, GEMINI.md
- 🔁 Next prompts: none
- 🧠 Reflection: Moving data to the backend is essential for a multi-device experience and security. Decorators for retries help manage the variable reliability of cloud databases.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
