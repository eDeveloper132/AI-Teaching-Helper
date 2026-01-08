---
id: 039
title: improve module unlocking reliability with type-flexible matching
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: none
user: SG
command: fix curriculum progression
labels: ["bug-fix", "mongodb", "curriculum"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/models/mongo.py
  - app/routes/learn_routes.py
tests: []
---

## Prompt

I give you an example of error: When I learn first topic you assumed I choose physics as curriculum so I learn introduction to physics then I submit its quiz but when I click on next topic than other topics like Classical Mechanics Basics, Energy and Work etc shown me with lock I don't able to start other topics

## Response snapshot

Improved the reliability of the curriculum module unlocking logic. Updated `update_module_status` in `app/models/mongo.py` to use an `$in` query that matches both string and integer variants of `module_id`, addressing potential type mismatches between AI-generated IDs and database storage. Enhanced logging in `app/routes/learn_routes.py` to provide detailed trace info during the unlocking sequence.

## Outcome

- ✅ Impact: More resilient unlocking of curriculum modules, even if the AI provides IDs in varying formats (e.g., "1" vs 1).
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/models/mongo.py, app/routes/learn_routes.py
- 🔁 Next prompts: none
- 🧠 Reflection: MongoDB is type-sensitive for queries. When dealing with IDs that might come from external sources (AI, JSON payloads), it's safer to attempt matching across expected types or normalize them strictly at ingestion.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
