# Data Model: Authentication

**Feature**: 003-auth-system

## Entities

### User
Stored in MongoDB `users` collection.

| Field | Type | Description |
|-------|------|-------------|
| `_id` | ObjectId | Primary Key |
| `email` | String | Unique index |
| `password_hash` | String | Hashed password |
| `created_at` | DateTime | |

## State Transitions
1. **Anonymous**: Can access root `/` and `/api/health`.
2. **Authenticated**: Can access `/api/learn`, `/api/submit`.
