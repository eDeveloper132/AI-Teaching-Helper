# Implementation Plan: Adaptive Learning Loop

**Branch**: `001-adaptive-learning-loop`
**Date**: 2026-01-08
**Spec**: [link](spec.md)
**Input**: Feature specification from `/specs/001-adaptive-learning-loop/spec.md`

## Summary

Implement a closed-loop adaptive learning system where agents (Tutor, Examiner, Analyst) interact to Teach, Test, Analyze, and Reteach.

## Technical Context

**Language/Version**: Python 3.10+
**Primary Dependencies**: Flask, OpenAI SDK (v1.0+), Pydantic v2, SQLAlchemy
**Storage**: SQLite
**Testing**: pytest
**Target Platform**: Local / Web Server
**Project Type**: Web Application (Backend)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Tech Stack: Python/Flask/OpenAI/Pydantic/SQLite (Compliant)
- [x] Structured Outputs: Pydantic v2 used for all Agent I/O (Compliant)
- [x] Handoffs: Service layer orchestrates strict Teacher -> Examiner -> Analyst flow (Compliant)
- [x] Stateless: State stored in SQLite, not in Agent instances (Compliant)

## Project Structure

### Documentation (this feature)

```text
specs/001-adaptive-learning-loop/
├── plan.md              # This file
├── research.md          # Technology decisions
├── data-model.md        # Pydantic schemas
├── quickstart.md        # Usage guide
├── contracts/           # OpenAPI spec
└── tasks.md             # Implementation tasks
```

### Source Code (repository root)

```text
# Application Factory Pattern
app/
├── __init__.py          # create_app()
├── models/              # Database models (SQLAlchemy)
│   ├── __init__.py
│   └── session.py       # Session, Quiz, Submission tables
├── schemas/             # Pydantic models (from data-model.md)
│   ├── __init__.py
│   └── adaptive.py      # Quiz, Question, AnalysisResult, etc.
├── services/            # Business Logic & Agent Interactions
│   ├── __init__.py
│   ├── tutor_service.py # Calls OpenAI for Explanation
│   ├── examiner_service.py # Calls OpenAI for Quiz
│   └── analyst_service.py  # Calls OpenAI for Analysis
├── routes/              # API Endpoints
│   ├── __init__.py
│   └── learn_routes.py  # /learn, /submit
└── prompts/             # System prompts
    ├── tutor.py
    ├── examiner.py
    └── analyst.py

tests/
├── conftest.py
├── unit/
│   ├── test_schemas.py
│   └── test_services.py
└── integration/
    └── test_routes.py
```

**Structure Decision**: Standard Flask Application Factory structure with clear separation of schemas (Pydantic), models (SQLAlchemy), and services (Agent logic).

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |