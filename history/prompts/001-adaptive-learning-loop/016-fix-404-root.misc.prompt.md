---
id: 016
title: fix 404 on root url
stage: misc
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 001-adaptive-learning-loop
branch: null
user: SG
command: explain 404
labels: ["api", "debugging"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/__init__.py
tests:
  - curl http://localhost:5000/
---

## Prompt

server is running but this found on browser: Not Found
The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again.

## Response snapshot

Explained that the server is an API-only application and has no root ("/") route defined. Provided the list of valid endpoints (/health, /api/learn, /api/submit) and suggested using tools like Postman or curl to interact with it.

## Outcome

- ✅ Impact: Clarified the "Not Found" error is expected behavior for the root URL on this API server.
- 🧪 Tests: n/a
- 📁 Files: n/a
- 🔁 Next prompts: none
- 🧠 Reflection: User likely expected a web UI, but this is a backend API project.

## Evaluation notes (flywheel)

- Failure modes observed: User confusion about API vs Web App.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Add a simple root route that prints "API is running" to avoid this confusion.
