# Research: Authentication System for EduLoop AI

**Feature**: 003-auth-system
**Date**: 2026-01-08

## Unknowns & Clarifications

### 1. Auth Strategy (Session vs JWT)
*   **Decision**: Session-based authentication using `Flask-Login`.
*   **Rationale**: Since the UI is served via Flask and we are currently a single-domain application, sessions provide a robust and simpler security model for the browser. It also integrates well with Flask's ecosystem.
*   **Alternatives**: JWT (Json Web Token). Rejected because it requires more complex client-side storage management (localStorage/Cookies) and state handling for this initial iteration.

### 2. Password Hashing
*   **Decision**: Use `Werkzeug.security` (which uses Scrypt/PBKDF2) or `bcrypt`.
*   **Rationale**: `Werkzeug` comes with Flask and is highly secure. No extra dependency needed if we stick to `generate_password_hash`.

### 3. User Persistence
*   **Decision**: Store user records in the existing MongoDB `users` collection.
*   **Rationale**: Consistency with the current data store.

## Technology Choices
*   **Library**: `Flask-Login` for session management.
*   **Hashing**: `Werkzeug.security`.
*   **Database**: MongoDB (existing `PyMongo`).

## Integration Patterns
*   Use a `@login_required` decorator on the `/api/learn` and `/api/submit` routes.
*   Create an `app/models/user.py` that implements the `UserMixin` for Flask-Login compatibility.
