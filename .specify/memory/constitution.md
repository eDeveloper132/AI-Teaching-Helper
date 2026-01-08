<!--
Sync Impact Report:
- Version change: 1.0.0 (New)
- Modified principles: Established I. Tech Stack, II. Agent Architecture, III. Code Quality.
- Added sections: None.
- Removed sections: Placeholder principles IV-VI and generic Sections 2 & 3.
- Templates requiring updates: None (Generic references used).
-->
# EduLoop-AI Constitution

## Core Principles

### I. Technology & Stack Standards
**Stack**: Python 3.10+, Flask (Application Factory pattern), OpenAI SDK (v1.0+), Pydantic v2 (Strict I/O), SQLite (via SQLAlchemy).

**Rationale**: Uniform stack ensures maintainability and compatibility. Pydantic v2 is strictly enforced for all data validation to ensure reliable agent I/O. Flask application factory pattern supports scalable testing and configuration.

### II. Agent Architecture & Interaction
**Structured Outputs Only**: Agents MUST never return raw text. They MUST return JSON validated by Pydantic models.
**The Handoff**: Strict workflow enforcement: Teacher Agent → Examiner Agent → Analyst Agent. The Teacher cannot grade; it must hand off.
**Stateless Logic**: Agents are functional units; state MUST be stored in the database, NOT in the Agent class.

### III. Code Quality & Security
**Type Hinting**: Mandatory for ALL functions to ensure code clarity and static analysis capability.
**Configuration**: Secrets and API keys MUST be loaded from `.env` files; never hardcoded.
**Prompts**: No hardcoded prompts in route handlers. Prompts MUST be stored in a separate `prompts/` directory or dictionary to allow independent iteration.

## Governance

**Version**: 1.0.0 | **Ratified**: 2026-01-08 | **Last Amended**: 2026-01-08

**Rules**: This constitution supersedes all other documentation. Amendments require team consensus and a version bump. All PRs must verify compliance with these principles.