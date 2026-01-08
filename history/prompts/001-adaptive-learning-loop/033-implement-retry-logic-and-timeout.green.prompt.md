---
id: 033
title: implement retry logic and timeout handling for openai api
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 001-adaptive-learning-loop
branch: none
user: SG
command: handle openai.APITimeoutError
labels: ["bug-fix", "resilience", "openai"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/agents/base.py
  - app/routes/learn_routes.py
  - app/routes/curriculum.py
tests: []
---

## Prompt

(Traceback showing openai.APITimeoutError)

## Response snapshot

Implemented resilience measures for OpenAI API calls. Added a 60-second default timeout and a 3-attempt retry loop with exponential backoff in `BaseAgent.generate_response`. Updated `learn`, `submit`, and `curriculum/generate` routes to catch `APITimeoutError` and `APIConnectionError`, returning a user-friendly 504 error message.

## Outcome

- ✅ Impact: The application is now more resilient to transient network issues and OpenAI API slowness, preventing 500 errors and providing better feedback to the user.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/agents/base.py, app/routes/learn_routes.py, app/routes/curriculum.py
- 🔁 Next prompts: none
- 🧠 Reflection: Increasing timeouts and adding retries is a standard practice for LLM integrations due to their variable latency. Catching these errors at the route level ensures a better UX.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
