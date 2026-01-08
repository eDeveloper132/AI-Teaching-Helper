# Data Model: Advanced Curriculum

**Feature**: 004-curriculum

## Entities

### Curriculum (MongoDB `curriculums`)
| Field | Type | Description |
|-------|------|-------------|
| `_id` | ObjectId | |
| `user_id` | String | Owner |
| `topic` | String | Main topic (e.g., "Python") |
| `difficulty` | String | Beginner, Intermediate, Advanced |
| `modules` | Array[Module] | List of sub-topics |
| `created_at` | DateTime | |

### Module (Embedded)
| Field | Type | Description |
|-------|------|-------------|
| `id` | String | Unique within curriculum |
| `title` | String | e.g., "Variables & Data Types" |
| `description` | String | Brief overview of what's covered |
| `status` | String | 'locked', 'unlocked', 'completed' |
| `score` | Float | Best score achieved |
| `session_id` | String | Reference to the learning session |

## API Contracts

### 1. Generate Curriculum
`POST /api/curriculum/generate`
- **Input**: `{ "topic": "...", "difficulty": "..." }`
- **Output**: Full Curriculum object.

### 2. Get Curriculum
`GET /api/curriculum/<id>`
- **Output**: Current state of the roadmap.

### 3. Unlock Next Module
`POST /api/curriculum/<id>/unlock`
- Logic handled internally by Analyst Agent after successful quiz.
