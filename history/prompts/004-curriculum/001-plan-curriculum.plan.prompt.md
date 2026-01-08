---
id: 026
title: plan advanced curriculum feature
stage: plan
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: 004-curriculum
user: SG
command: /sp.plan
labels: ["curriculum", "advanced-learning", "agent-orchestration"]
links:
  spec: specs/004-curriculum/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/004-curriculum/spec.md
  - specs/004-curriculum/plan.md
  - specs/004-curriculum/research.md
  - specs/004-curriculum/data-model.md
  - GEMINI.md
tests: []
---

## Prompt

/sp.plan Make it advanced for user that wants to learn something from our website by yourself think it.

## Response snapshot

Proposed a major upgrade to the platform: **Multi-Module Adaptive Curriculum**.
- Introduced a new **Designer Agent** to plan structured learning paths.
- Added **Sequential Unlocking** logic to enforce mastery before progression.
- Defined **Curriculum & Module entities** for persistent state management.
- Phased implementation: Agent -> Persistence -> API -> UI -> Mastery Loop.

## Outcome

- ✅ Impact: Strategic shift from one-off responses to a structured educational product.
- 🧪 Tests: n/a (planning phase)
- 📁 Files: specs/004-curriculum/*
- 🔁 Next prompts: /sp.tasks
- 🧠 Reflection: Building a curriculum-first experience leverages the "Adaptive" promise of the app by ensuring foundational knowledge is verified before advanced topics are presented.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
