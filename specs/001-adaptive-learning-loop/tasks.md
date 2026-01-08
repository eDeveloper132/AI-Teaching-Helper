# Tasks: Adaptive Learning Loop

**Input**: Design documents from `/specs/001-adaptive-learning-loop/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included per Constitution requirements (Principle III: Code Quality).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Root**: `app/` (Application Factory)
- **Schemas**: `app/schemas/` (Pydantic)
- **Models**: `app/models/` (SQLAlchemy)
- **Services**: `app/services/` (Agent Logic)
- **Routes**: `app/routes/` (API)
- **Tests**: `tests/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project skeleton (folders: app/models, app/schemas, app/services, app/routes, app/prompts, tests) in `.`
- [x] T002 Initialize Flask Application Factory with configuration in `app/__init__.py`
- [x] T003 [P] Configure environment variables handling (OPENAI_API_KEY) in `config.py` and `.env.example`
- [x] T004 [P] Setup pytest configuration and fixtures in `tests/conftest.py`

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T005 Setup SQLAlchemy database connection and base model in `app/models/__init__.py`
- [x] T006 Create Pydantic BaseModels (Question, Quiz, DifficultyLevel) in `app/schemas/adaptive.py`
- [ ] T007 Create SQLAlchemy models (Session, Quiz, Submission) in `app/models/session.py`
- [x] T008 Implement OpenAI client wrapper/helper in `app/services/__init__.py` (or shared util)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Standard Learning Flow (Progression) (Priority: P1)

**Goal**: User requests a topic, receives explanation/quiz, submits correct answers, and gets a progression plan.

**Independent Test**: Verify `/api/learn` returns quiz, and `/api/submit` returns success analysis.

### Tests for User Story 1
- [ ] T009 [P] [US1] Create unit tests for Tutor Service explanation generation in `tests/unit/test_services.py`
- [ ] T010 [P] [US1] Create unit tests for Examiner Service quiz generation in `tests/unit/test_services.py`
- [x] T011 [P] [US1] Create integration tests for `/api/learn` endpoint in `tests/integration/test_routes.py`

### Implementation for User Story 1
- [x] T012 [P] [US1] Implement `TutorAgent` logic (explanation generation) in `app/services/tutor_service.py`
- [x] T013 [P] [US1] Implement `ExaminerAgent` logic (quiz generation) in `app/services/examiner_service.py`
- [x] T014 [US1] Implement `/api/learn` route to orchestrate Tutor and Examiner in `app/routes/learn_routes.py`
- [x] T015 [US1] Define `AnalysisResult`, `ProgressionPlan` schemas in `app/schemas/adaptive.py`
- [x] T016 [US1] Implement `AnalystAgent` basic grading logic (score calc) in `app/services/analyst_service.py`
- [x] T017 [US1] Implement `/api/submit` route for grading and progression in `app/routes/learn_routes.py`

**Checkpoint**: User Story 1 fully functional (Teach -> Test -> Analyze Success)

---

## Phase 4: User Story 2 - Remedial Learning Flow (Reteach) (Priority: P1)

**Goal**: User fails quiz, receives remedial plan and re-explanation with new style.

**Independent Test**: Verify `/api/submit` with low score triggers remedial plan and new explanation.

### Tests for User Story 2
- [ ] T018 [P] [US2] Create unit tests for Analyst Service remedial logic in `tests/unit/test_services.py`
- [ ] T019 [P] [US2] Create integration tests for remedial flow in `tests/integration/test_routes.py`

### Implementation for User Story 2
- [x] T020 [P] [US2] Define `RemedialPlan` and `TeachingStyle` schemas in `app/schemas/adaptive.py`
- [x] T021 [US2] Update `AnalystAgent` to generate Remedial Plan on failure in `app/services/analyst_service.py`
- [ ] T022 [US2] Update `TutorAgent` to accept `style` parameter for re-teaching in `app/services/tutor_service.py`
- [x] T023 [US2] Update `/api/submit` to handle remedial loop (trigger Tutor again) in `app/routes/learn_routes.py`

**Checkpoint**: User Story 2 fully functional (Teach -> Test -> Fail -> Analyze Remedial -> Reteach)

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T024 [P] Add prompt templates to `app/prompts/` to remove hardcoded strings from services
- [ ] T025 Ensure consistent error handling (HTTP 500/400) across all routes
- [ ] T026 Verify Pydantic validation strictness across all Agent outputs
- [ ] T027 Run full test suite and ensure all tests pass

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: No dependencies
- **Foundational (Phase 2)**: Depends on Setup
- **User Story 1 (Phase 3)**: Depends on Foundational
- **User Story 2 (Phase 4)**: Depends on User Story 1 (extends Analyst logic)
- **Polish (Phase 5)**: Depends on US2

### Parallel Opportunities
- T012 (Tutor) and T013 (Examiner) can be implemented in parallel.
- T015 (Schemas) and T016 (Analyst Logic) can overlap.
- Test creation can run parallel to implementation.

## Implementation Strategy

### MVP First (User Story 1)
1. Complete Phase 1 & 2.
2. Build Tutor & Examiner services.
3. Build `/api/learn` endpoint.
4. Build Analyst service (success path).
5. Build `/api/submit` endpoint.
6. Verify Standard Flow.

### Incremental Delivery (User Story 2)
1. Add Remedial schemas.
2. Extend Analyst for failure path.
3. Extend Tutor for styles.
4. Connect the Reteach loop in `/api/submit`.
5. Verify Remedial Flow.
