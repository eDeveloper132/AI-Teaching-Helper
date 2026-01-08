# Research: Add View Performance Button

**Feature**: Add View Performance button on /api/curriculum/latest page (Curriculum View)
**Date**: 2026-01-08

## Unknowns & Clarifications
- **None identified.** The task is a straightforward UI enhancement using existing functions.

## Decisions

### 1. Button Placement
- **Decision**: Place the "View Performance" button in the `view-curriculum` container, likely near the "Start New Topic" button at the bottom, or as a secondary action in the header.
- **Rationale**: The user wants to view performance *while* on the curriculum page. The bottom action area is consistent with other views.
- **Alternatives**:
    - **Top Header**: Already has user profile/stats, but a dedicated button is more explicit.
    - **Sidebar**: No sidebar exists in the current mobile-first layout.

### 2. Interaction
- **Decision**: Use the existing `switchView('performance')` function.
- **Rationale**: The `performance` view and logic already exist (implemented in previous steps). We just need a trigger.