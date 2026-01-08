# Quickstart: Adaptive Learning Loop

## Prerequisites

- Python 3.10+
- OpenAI API Key

## Setup

1. **Install Dependencies**:
   ```bash
   pip install flask pydantic openai sqlalchemy
   ```

2. **Environment**:
   Create `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   FLASK_APP=app
   ```

## Running the App

```bash
flask run --debug
```

## Testing the Loop

1. **Start Learning**:
   ```bash
   curl -X POST http://127.0.0.1:5000/api/learn \
     -H "Content-Type: application/json" \
     -d '{"topic": "Photosynthesis"}'
   ```
   *Response: `{ "explanation": "...", "quiz": { ... }, "session_id": "123" }`*

2. **Submit Answers (Pass Scenario)**:
   ```bash
   curl -X POST http://127.0.0.1:5000/api/submit \
     -H "Content-Type: application/json" \
     -d 
     '{
       "session_id": "123",
       "answers": [
         {"question_id": 1, "selected_option_index": 0},
         {"question_id": 2, "selected_option_index": 2},
         {"question_id": 3, "selected_option_index": 1}
       ]
     }'
   ```
   *Response: `{ "score": 100, "passed": true, "progression_plan": { ... } }`*

