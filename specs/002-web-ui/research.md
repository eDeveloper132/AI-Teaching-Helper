# Research: Web UI for Adaptive Learning

**Feature**: 002-web-ui
**Date**: 2026-01-08

## Unknowns & Clarifications

### 1. Serving Strategy
*   **Question**: How to serve the HTML file from the existing Flask app?
*   **Decision**: Serve `index.html` from the `static` folder (or `templates`) via a new root route (`/`).
*   **Rationale**: Simplest integration. We can add a `web_routes.py` or modify `app/__init__.py`. Given the project structure, a dedicated `web_routes` blueprint is cleaner.

### 2. UI Architecture
*   **Question**: Single Page App (SPA) or Multi-page?
*   **Decision**: Single HTML file acting as a simple SPA.
*   **Rationale**: The flow is linear (Start -> Quiz -> Result) and simple. No need for complex routing libraries. Vanilla JS + DOM manipulation is sufficient and fast.

### 3. Tailwind Configuration
*   **Question**: How to customize Tailwind (colors/fonts) with CDN?
*   **Decision**: Use `tailwind.config` object within the `<script>` tag.
*   **Rationale**: Standard way for Play CDN. Allows us to define a custom color palette (e.g., "brand" colors) to make it "beautiful".

## Technology Choices

*   **Frontend**: HTML5 + Vanilla JavaScript.
*   **Styling**: Tailwind CSS (v3.4+) via CDN.
*   **Icons**: Heroicons (SVG) or Phosphor Icons via CDN (optional, but good for "beautiful").
*   **Backend**: Flask (Existing).

## Implementation Plan (Draft)

1.  Create `app/static/index.html`.
2.  Create `app/static/js/app.js` (or inline for simplicity, but separate is better).
3.  Create `app/routes/web_routes.py` to serve the static file.
4.  Register blueprint in `app/__init__.py`.
