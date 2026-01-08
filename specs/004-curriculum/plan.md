# Implementation Plan: View Performance Button

**Branch**: `004-curriculum` | **Date**: 2026-01-08 | **Spec**: `specs/004-curriculum/spec.md`
**Input**: Add View Performance button on /api/curriculum/latest page

## Summary

Add a "View Performance" button to the Curriculum Map view (`view-curriculum`) in the frontend. This button will trigger the existing `switchView('performance')` function, allowing users to check their academic performance stats without returning to the start screen.

## Technical Context

**Language/Version**: Python 3.10+, HTML5/JS
**Primary Dependencies**: Flask, Tailwind CSS
**Storage**: MongoDB (Atlas) - No schema changes
**Testing**: Manual UI verification
**Target Platform**: Web (Responsive)
**Project Type**: Web application
**Performance Goals**: N/A (Client-side interaction)
**Constraints**: Must match existing UI style (Tailwind)
**Scale/Scope**: Single UI element addition

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Technology & Stack**: Compliant (HTML/JS/Tailwind).
- **II. Agent Architecture**: N/A (UI only).
- **III. Code Quality**: N/A.

## Project Structure

### Documentation (this feature)

```text
specs/004-curriculum/
├── plan.md              # This file
├── research.md          # UI decisions
├── data-model.md        # Unchanged
└── tasks.md             # To be created
```

### Source Code (repository root)

```text
app/
├── static/
│   ├── index.html       # Add button HTML
│   └── js/
│       └── app.js       # Add event listener
```

**Structure Decision**: Standard web frontend modification.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |