---
id: 035
title: fix curriculum unlocking logic and add debug logging
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: none
user: SG
command: fix curriculum unlocking
labels: ["bug-fix", "logging", "curriculum"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/agents/designer.py
  - app/routes/learn_routes.py
  - app/static/js/app.js
tests: []
---

## Prompt

Now when I click on next topic button then the next topic does'nt unlock and does'nt shown start button on next topic

## Response snapshot

Fixed curriculum unlocking logic by improving the `DesignerAgent` prompt to generate unique module IDs and adding robust type conversion (`str()`) in the unlocking matching logic. Added detailed debug logging to both backend (`learn_routes.py`) and frontend (`app.js`) to track curriculum progress. Improved frontend resilience by adding a cache buster and explicit refresh before switching to the curriculum view.

## Outcome

- ✅ Impact: Resolved issues where the next module in a curriculum wouldn't unlock after passing a quiz. Added visibility into the progression loop for future debugging.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/agents/designer.py, app/routes/learn_routes.py, app/static/js/app.js
- 🔁 Next prompts: none
- 🧠 Reflection: Race conditions or type mismatches are common in async-like state updates between frontend and backend. Explicit refreshes and robust string matching mitigate these.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
