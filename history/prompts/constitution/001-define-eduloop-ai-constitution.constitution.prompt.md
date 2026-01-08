---
id: 001
title: Define EduLoop-AI Constitution
stage: constitution
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: none
branch: main
user: SG
command: /sp.constitution
labels: ["governance", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 []
---

## Prompt

/sp.constitution Create a 'docs/constitution.md' file.
Project Name: EduLoop-AI

1. TECH STACK:
   - Language: Python 3.10+
   - Web Framework: Flask (Application Factory pattern)
   - AI Wrapper: OpenAI SDK (v1.0+)
   - Data Validation: Pydantic v2 (Strictly used for ALL Agent Inputs/Outputs)
   - Database: SQLite (via SQLAlchemy) for session persistence.

2. AGENTIC RULES:
   - "Structured Outputs Only": Agents must never return raw text. They must return JSON validated by Pydantic models.
   - "The Handoff": The Teacher Agent cannot grade; it must hand off to the Examiner Agent. The Examiner must hand off to the Analyst Agent.
   - "Stateless Logic": Agents should be functional; state is stored in the DB, not in the Agent class.

3. CODING STANDARDS:
   - Type hinting is mandatory for all functions.
   - Use .env for API keys.
   - No hardcoded prompts in the routes; keep prompts in a separate `prompts/` directory or dictionary.

## Response snapshot

Updated .specify/memory/constitution.md with EduLoop-AI specifics (Tech Stack, Agentic Rules, Coding Standards). Validated against dependent templates.

## Outcome

- ✅ Impact: Established project governance and technical stack.
- 🧪 Tests: N/A
- 📁 Files: Updated constitution.md
- 🔁 Next prompts: Create specs or plan.
- 🧠 Reflection: Constitution created successfully.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): None
