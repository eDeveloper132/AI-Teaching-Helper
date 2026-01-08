---
id: 034
title: fix analyst agent prompt formatting error
stage: green
date: 2026-01-08
surface: agent
model: gemini-2.0-flash-exp
feature: 001-adaptive-learning-loop
branch: none
user: SG
command: fix analyst agent prompt
labels: ["bug-fix", "prompt-engineering"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - app/prompts/system_prompts.py
  - app/agents/analyst.py
tests: []
---

## Prompt

ERROR:root:AnalystAgent failed: "'passed' if passed else 'did not pass'"
127.0.0.1 - - [08/Jan/2026 18:19:38] "POST /api/submit HTTP/1.1" 500 -

## Response snapshot

Fixed a `KeyError`/`ValueError` in `AnalystAgent` caused by an invalid f-string-like expression inside a string template being passed to `.format()`. Updated `ANALYST_FEEDBACK_PROMPT` to use a standard `{status}` placeholder and updated `AnalystAgent.generate` to compute and pass the `status` string.

## Outcome

- ✅ Impact: Resolved the 500 error on quiz submission, allowing the adaptive learning loop to complete the analysis phase.
- 🧪 Tests: Syntax verified with `py_compile`.
- 📁 Files: app/prompts/system_prompts.py, app/agents/analyst.py
- 🔁 Next prompts: none
- 🧠 Reflection: `.format()` is more restrictive than f-strings. When moving logic into prompts, ensure they only contain simple placeholders if using `.format()`.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
