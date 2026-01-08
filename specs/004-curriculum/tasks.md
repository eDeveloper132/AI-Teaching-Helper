# Tasks: View Performance Button

**Feature**: Add View Performance button on /api/curriculum/latest page
**Phase**: Implementation
**Spec**: `specs/004-curriculum/spec.md`
**Plan**: `specs/004-curriculum/plan.md`

## Phase 1: Setup
*Goal: Ensure project environment is ready.*

- [x] T001 Verify project structure and file access for `app/static/index.html` and `app/static/js/app.js`

## Phase 2: Implementation (User Story 1 Enhancement)
*Goal: Add the button and connect it to existing logic.*

**User Story Goal**: As a learner, I want to access my performance stats directly from the curriculum view so I can track my progress without restarting.

**Independent Test Criteria**:
- Button appears in the "Roadmap" view.
- Clicking the button switches the view to "Academic Performance".
- The "Back to Dashboard" button in the performance view returns to the start (or curriculum) view.

**Tasks**:
- [x] T002 [US1] Add "View Performance" button HTML to `view-curriculum` container in `app/static/index.html`
- [x] T003 [US1] Implement event listener for `btn-curriculum-performance` in `app/static/js/app.js` to call `switchView('performance')`
- [x] T004 [US1] Update `updateUIForView` in `app/static/js/app.js` to ensure the button is properly initialized/displayed

## Phase 3: Polish
*Goal: Ensure UI consistency and verify flow.*

- [x] T005 [P] Style the button using Tailwind CSS to match existing "Start New Topic" or secondary buttons in `app/static/index.html`
- [x] T006 [P] Verify responsiveness on mobile/desktop in `app/static/index.html`
- [x] T007 Verify the "Back to Dashboard" button on the Performance page works correctly (existing function check)

## Implementation Strategy
- **MVP**: Add the button and make it functional (T002, T003).
- **Polish**: Ensure it looks good and fits the theme (T005).

## Dependencies
- T002 -> T003 -> T004
- T005 can be done in parallel with T002/T003 if HTML structure is agreed upon.

## Parallel Execution Examples
- T005 (Styling) can be refined while T003 (Logic) is being implemented, provided the button ID is constant.