# Tasks: Full Authentication System

**Input**: Design documents from `/specs/003-auth-system/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/auth.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Install `flask-login` using `pip install flask-login` and update `requirements.txt`
- [X] T002 Initialize `LoginManager` in `app/__init__.py` and configure `user_loader`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 [P] Implement `User` model and mixin in `app/models/user.py` to interface with MongoDB `users` collection
- [X] T004 [P] Create helper functions for password hashing in `app/models/user.py` using `werkzeug.security`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Signup (Priority: P1) 🎯 MVP

**Goal**: Enable new users to create an account.

**Independent Test**: Successfully call `POST /api/auth/register` and verify a new document in MongoDB `users` collection.

### Tests for User Story 1
- [X] T005 [P] [US1] Create unit test for user registration in `tests/unit/test_auth.py` (Must fail initially)

### Implementation for User Story 1
- [X] T006 [US1] Implement registration endpoint logic in `app/routes/auth_routes.py` (Check for existing email, hash password, insert to DB)
- [X] T007 [US1] Register `auth_bp` blueprint in `app/__init__.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - User Login & Logout (Priority: P1)

**Goal**: Enable registered users to log in and out.

**Independent Test**: Successfully call `POST /api/auth/login` and verify session cookie, then call `POST /api/auth/logout`.

### Tests for User Story 2
- [X] T008 [P] [US2] Create unit test for user login and logout in `tests/unit/test_auth.py` (Must fail initially)

### Implementation for User Story 2
- [X] T009 [US2] Implement login endpoint logic in `app/routes/auth_routes.py` using `flask_login.login_user`
- [X] T010 [US2] Implement logout endpoint logic in `app/routes/auth_routes.py` using `flask_login.logout_user`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Protected Routes (Priority: P2)

**Goal**: Ensure core features are only accessible to authenticated users.

**Independent Test**: Verify `GET /api/learn` returns 401 for anonymous users and 200 for logged-in users.

### Tests for User Story 3
- [X] T011 [P] [US3] Create integration test for route protection in `tests/integration/test_auth_protection.py`

### Implementation for User Story 3
- [x] T012 [US3] Add `@login_required` decorator to learning routes in `app/routes/learn_routes.py`
- [x] T013 [US3] Ensure `current_user` is used to contextually load data in `app/routes/learn_routes.py` (if applicable)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & UI Integration

**Purpose**: Improvements that affect multiple user stories and frontend integration.

- [X] T014 Update `app/static/index.html` to include Login and Signup modal/forms using Tailwind CSS
- [X] T015 Update `app/static/js/app.js` to handle Auth state (logged in/out) and API calls for register/login/logout
- [X] T016 [P] Add user-friendly error messages for auth failures in the UI
- [X] T017 Run final verification loop and validate `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2)
- **User Story 2 (P2)**: Depends on US1 (need users to log in)
- **User Story 3 (P3)**: Depends on US2 (need login capability to verify protection)

### Parallel Example: User Stories
```bash
# Once Foundational is done:
# Developer A starts US1
# Developer B can prepare UI skeletons for US1/US2 (T014)
```

---

## Implementation Strategy

### MVP First (Signup & Login)
1. Complete Setup & Foundation.
2. Complete US1 & US2.
3. Verify full auth loop (Register -> Login -> Logout).

### Incremental Delivery
1. Foundation ready.
2. US1 added -> Test signup.
3. US2 added -> Test login.
4. US3 added -> Secure system.
5. UI Polish -> Integrated UX.
