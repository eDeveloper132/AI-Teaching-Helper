# Research: Adaptive Learning Loop

## Decisions & Rationale

### 1. Pydantic v2 + OpenAI Structured Outputs
**Decision**: Use Pydantic v2 `BaseModel` definitions directly with OpenAI's `response_format` (for newer models) or function calling (for compatibility) to enforce JSON schemas.
**Rationale**: 
- Constitution mandates "Structured Outputs Only" and Pydantic v2.
- OpenAI's SDK v1.0+ supports passing Pydantic models to `tools` or `response_format` to guarantee schema adherence.
- Pydantic v2 offers strict mode and better performance.

### 2. Flask Application Factory Pattern
**Decision**: Standardize on the Application Factory pattern (`create_app()`).
**Rationale**:
- Constitution requirement.
- Allows creating multiple instances of the app (e.g., for testing with different configs).
- Prevents circular import issues common in simple Flask apps.

### 3. Agent Orchestration via Service Layer
**Decision**: Implement agents as stateless services (`app/services/tutor_service.py`, etc.) rather than persistent objects.
**Rationale**:
- Constitution mandates "Stateless Logic".
- Services will handle the logic of constructing prompts, calling OpenAI, and validating responses with Pydantic.
- Routes will only handle HTTP request/response parsing and delegate to services.

## Alternatives Considered

- **LangChain**: Rejected. Constitution implies direct OpenAI SDK usage ("AI Wrapper: OpenAI SDK (v1.0+)"). Keeping it simple and explicit prevents abstraction overhead.
- **Single Monolithic Agent**: Rejected. Spec explicitly separates concerns (Tutor vs Examiner vs Analyst) for modularity and distinct "Handoff" logic.

## Open Questions Resolved

- **Q: How to handle strict Pydantic compliance?**
  - A: Use `instructor` library (if allowed) or standard OpenAI tool calling with `model_validate_json()` from Pydantic. Given "OpenAI SDK (v1.0+)" only in stack, we will stick to native SDK tool definitions derived from Pydantic schemas.
