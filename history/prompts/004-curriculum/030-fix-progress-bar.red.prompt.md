---
id: 030
title: fix curriculum progress bar synchronization
stage: red
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 004-curriculum
branch: 004-curriculum
user: SG
command: fix progress bar
labels: ["bugfix", "ui", "ux", "progress-tracking"]
links:
  spec: specs/004-curriculum/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - app/static/index.html
  - app/static/js/app.js
tests: []
---

## Prompt

After quiz submission the completion progress bar not improves check it.

## Response snapshot

Fixed the curriculum progress bar synchronization. 
Key changes:
- Added a dedicated "Curriculum Progress" bar to the quiz result screen.
- Updated the header's "Overall Progress" bar to automatically switch to showing active curriculum progress when a roadmap is in progress.
- Fixed a bug where total topics were incremented even on quiz failure.
- Ensured immediate UI sync with backend data by calling `updateStatsDisplay` after the curriculum state is refreshed from the API.

## Outcome

- ✅ Impact: Users now get immediate visual feedback on their roadmap progress after passing a quiz.
- 🧪 Tests: n/a (UI/UX fix)
- 📁 Files: Updated static assets.
- 🔁 Next prompts: none
- 🧠 Reflection: The mismatch was caused by the header progress bar being tied to a fixed "20 total topics" goal, while curriculum modules were a dynamic subset.

## Evaluation notes (flywheel)

- Failure modes observed: Confusion between overall and roadmap-specific progress.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
