---
id: 038
title: fix switchview missing curriculum view and improve start new topic UX
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: none
user: SG
command: fix Start New Topic button
labels: ["bug-fix", "ui-ux", "javascript"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/static/js/app.js
tests: []
---

## Prompt

Start New Topic button not working

## Response snapshot

Fixed a bug in `switchView` where the `view-curriculum` container was not being hidden when transitioning to other views. This caused the "Start New Topic" button to appear non-functional as the curriculum view remained on screen. Also improved the "Start New Topic" functionality by clearing the topic input field when clicked.

## Outcome

- ✅ Impact: The "Start New Topic" button now correctly transitions the user back to the initial start screen and clears previous input.
- 🧪 Tests: manual verification of view transitions.
- 📁 Files: app/static/js/app.js
- 🔁 Next prompts: none
- 🧠 Reflection: Centralized view management functions must be kept in sync with the HTML structure. If a new top-level view container is added, it must be registered in the transition logic.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
