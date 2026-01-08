# Data Model: Web UI State

**Feature**: 002-web-ui

## UI State Entities

### AppState
Manages the global state of the Single Page Application.

| Field | Type | Description |
|-------|------|-------------|
| `currentView` | String | One of: 'start', 'loading', 'explanation', 'quiz', 'result', 'error' |
| `topic` | String | The user-entered topic |
| `sessionId` | String | UUID returned from `/api/learn` |
| `explanation` | Object | The Explanation object from API |
| `quiz` | Object | The Quiz object from API |
| `answers` | Object | Map of `{ questionId: selectedIndex }` |
| `result` | Object | The AnalysisResult object from `/api/submit` |
| `error` | String | Current error message if any |

### Explanation (API Contract)
| Field | Type | Description |
|-------|------|-------------|
| `topic` | String | |
| `content` | String | Markdown content |
| `style` | String | |

### Quiz (API Contract)
| Field | Type | Description |
|-------|------|-------------|
| `topic` | String | |
| `difficulty` | String | |
| `questions` | Array[Question] | |

### Question (API Contract)
| Field | Type | Description |
|-------|------|-------------|
| `id` | Integer | |
| `text` | String | |
| `options` | Array[String] | |
