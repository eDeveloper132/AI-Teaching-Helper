# Tasks: MongoDB Migration

**Input**: Change request "switch to MongoDB"
**Prerequisites**: Existing Flask app with Pydantic schemas.

## Phase 1: Configuration & Setup

- [x] T001 Update `requirements.txt` to add `pymongo` and `flask-pymongo` (remove `sqlalchemy` if unused).
- [x] T002 Update `.env.example` to replace `DATABASE_URL` with `MONGO_URI`.
- [x] T003 Update `config.py` to read `MONGO_URI`.
- [x] T004 Initialize PyMongo in `app/__init__.py` and expose `db` object.

## Phase 2: Data Models (MongoDB)

- [x] T005 Create `app/models/mongo.py` to define helper functions or collection access (Session, Quiz, Submission).
- [x] T006 Update `app/schemas/adaptive.py` if needed to handle MongoDB `_id` (ObjectId) serialization (optional, or just use string IDs).

## Phase 3: Integration (Replace In-Memory Storage)

- [x] T007 Update `app/routes/learn_routes.py` to save Session/Quiz to MongoDB in `/learn`.
- [x] T008 Update `app/routes/learn_routes.py` to retrieve Session/Quiz from MongoDB in `/submit`.
- [x] T009 Update `app/routes/learn_routes.py` to save Submission/Analysis to MongoDB in `/submit`.

## Phase 4: Verification

- [x] T010 Verify `.env` has valid `MONGO_URI`.
- [x] T011 Run `tests/integration/test_routes.py` (update if needed for DB fixture) to ensure loop still works.

