# Tasks: Web UI for Adaptive Learning

**Feature**: 002-web-ui

## Phase 1: Setup

*Goal: Initialize frontend structure and backend serving capability.*

- [x] T001 Create static directory structure for frontend assets in `app/static/js` and `app/static/css`
- [x] T002 Create `app/routes/web_routes.py` with a blueprint to serve `index.html` at the root route `/`
- [x] T003 Register the new `web_bp` blueprint in `app/__init__.py` to make the UI accessible

## Phase 2: User Story 1 - Start Learning Session

*Goal: Enable users to enter a topic, receive an explanation, and view it.*

**Independent Test**:
- Open `http://localhost:5000/`.
- Enter "Biology".
- Click "Start Learning".
- Verify loading spinner appears.
- Verify explanation text is displayed.

**Tasks**:
- [x] T004 [US1] Create `app/static/index.html` with basic HTML5 boilerplate and Tailwind CSS Play CDN script
- [x] T005 [P] [US1] Implement "Start Screen" UI in `app/static/index.html` (Topic input field, Start button) using Tailwind classes
- [x] T006 [P] [US1] Implement "Loading State" UI in `app/static/index.html` (Spinner/Skeleton loader) hidden by default
- [x] T007 [P] [US1] Implement "Explanation Screen" UI in `app/static/index.html` (Content container, "Take Quiz" button) hidden by default
- [x] T008 [US1] Create `app/static/js/app.js` and implement state management (`AppState` object from data model)
- [x] T009 [US1] Implement `startLearning(topic)` function in `app/static/js/app.js` to call `POST /api/learn`
- [x] T010 [US1] Wire up "Start" button event listener to trigger `startLearning` and handle UI transitions (Start -> Loading -> Explanation)

## Phase 3: User Story 2 - Take Quiz and View Results

*Goal: Enable users to take the quiz and see their analysis results.*

**Independent Test**:
- From Explanation screen, click "Take Quiz".
- Select answers for 3 questions.
- Click "Submit".
- Verify score and feedback are displayed.

**Tasks**:
- [x] T011 [P] [US2] Implement "Quiz Screen" UI in `app/static/index.html` (Question container, Options list, Submit button) hidden by default
- [x] T012 [P] [US2] Implement "Result Screen" UI in `app/static/index.html` (Score display, Feedback text, Remedial content area, "Restart" button) hidden by default
- [x] T013 [US2] Implement `renderQuiz(quizData)` function in `app/static/js/app.js` to dynamically generate questions
- [x] T014 [US2] Implement `submitQuiz()` function in `app/static/js/app.js` to collect answers and call `POST /api/submit`
- [x] T015 [US2] Implement `renderResults(resultData)` function in `app/static/js/app.js` to display score, feedback, and remedial content
- [x] T016 [US2] Wire up "Take Quiz", "Submit", and "Restart" button event listeners in `app/static/js/app.js`

## Phase 4: Polish & Cross-Cutting Concerns

*Goal: Ensure the UI is beautiful, responsive, and robust.*

- [x] T017 Customize Tailwind config in `app/static/index.html` to use a specific brand color palette (e.g., Indigo/Teal)
- [x] T018 Add error handling in `app/static/js/app.js` to display user-friendly messages on API failures
- [x] T019 [P] Add simple animations/transitions between views (e.g., fade-in) using Tailwind utility classes

## Dependencies

1. **Phase 1** (Setup) must be completed first.
2. **Phase 2** (US1) depends on Phase 1.
3. **Phase 3** (US2) depends on Phase 2 (needs `session_id` from US1).
4. **Phase 4** (Polish) can be done partially in parallel but best reserved for final cleanup.

## Implementation Strategy

- **MVP**: Complete Phase 1 & 2. Verify we can get an explanation.
- **Full Loop**: Complete Phase 3. Verify we can finish a quiz.
- **Polish**: Complete Phase 4. Improve visuals.