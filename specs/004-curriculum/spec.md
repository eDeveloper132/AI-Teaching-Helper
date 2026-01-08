# Feature Specification: Multi-Module Adaptive Curriculum

**Feature Branch**: `004-curriculum`  
**Created**: 2026-01-08  
**Status**: Draft  
**Input**: Make it advanced for user that wants to learn something from our website

## User Scenarios & Testing

### User Story 1 - Structured Learning Path (Priority: P1)
As a learner, I want to receive a multi-module curriculum for my chosen topic so that I can learn in a structured, manageable way.

**Why this priority**: Moves the platform from "one-off answers" to a "learning journey".

**Acceptance Scenarios**:
1. **Given** a user enters "Web Development", **When** they click start, **Then** AI generates 3-5 distinct modules (e.g., HTML, CSS, JS) with titles and descriptions.
2. **Given** a curriculum is generated, **When** the user views it, **Then** they see their overall progress.

---

### User Story 2 - Progressive Unlock (Priority: P1)
As a learner, I want to unlock modules sequentially by passing quizzes so that I ensure I've mastered foundational concepts before moving on.

**Why this priority**: Core "Adaptive" loop functionality at scale.

**Acceptance Scenarios**:
1. **Given** a 3-module curriculum, **When** Module 1 is incomplete, **Then** Module 2 and 3 are "locked".
2. **Given** a user passes the Module 1 quiz, **When** they return to the curriculum, **Then** Module 2 is "unlocked".

---

### User Story 3 - Depth Selection (Priority: P2)
As a learner, I want to choose my starting level (Beginner, Intermediate, Advanced) so that the curriculum matches my existing knowledge.

**Why this priority**: Improves user targeting and satisfaction.

---

## Requirements

### Functional Requirements
- **FR-001**: Implement **Curriculum Agent** to generate a list of sub-topics (modules) for any given input.
- **FR-002**: Persist curriculum state in MongoDB (linked to the User).
- **FR-003**: Implement "Module State" (Locked, Unlocked, Completed).
- **FR-004**: Update UI to display a "Curriculum Map" view instead of jumping straight to an explanation.
- **FR-005**: Integrate existing Teacher/Examiner logic to work on a per-module basis.

### Key Entities
- **Curriculum**: `id`, `user_id`, `topic`, `difficulty`, `modules[]`.
- **Module**: `id`, `title`, `description`, `status`, `explanation_id`, `quiz_id`.

## Success Criteria
- **SC-001**: Users can successfully generate and complete a 3+ module curriculum.
- **SC-002**: Mastery check (quiz) correctly triggers module unlocking.