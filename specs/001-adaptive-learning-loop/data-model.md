# Data Model: Adaptive Learning Loop

## Pydantic Models

### 1. Quiz Generation

```python
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field

class DifficultyLevel(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class Question(BaseModel):
    id: int = Field(..., description="Unique ID for the question (1, 2, 3)")
    text: str = Field(..., description="The question text")
    options: List[str] = Field(..., description="List of 4 possible answers", min_length=4, max_length=4)
    correct_answer_index: int = Field(..., description="Index of the correct answer (0-3)")

class Quiz(BaseModel):
    topic: str
    difficulty: DifficultyLevel
    questions: List[Question] = Field(..., min_length=3, max_length=3, description="Exactly 3 questions")
```

### 2. User Interaction

```python
class UserAnswer(BaseModel):
    question_id: int
    selected_option_index: int

class QuizSubmission(BaseModel):
    quiz_id: str = Field(..., description="Reference to the generated quiz") # In stateless, might need to re-send quiz or store it. 
    # Decision: For MVP stateless, we might assume client sends back context or we store in DB. 
    # Constitution says "state is stored in the DB". 
    answers: List[UserAnswer]
```

### 3. Analysis & Feedback

```python
class TeachingStyle(str, Enum):
    ANALOGY = "Analogy"
    SIMPLIFIED = "Simplified"
    SOCRATIC = "Socratic"
    DIRECT = "Direct"

class RemedialPlan(BaseModel):
    weak_concepts: List[str] = Field(..., description="List of specific concepts the user missed")
    suggested_style: TeachingStyle = Field(..., description="Recommended style for re-teaching")
    remedial_explanation: str = Field(..., description="The re-generated explanation based on this plan")

class ProgressionPlan(BaseModel):
    next_topic: str = Field(..., description="Suggestion for the next topic")
    next_difficulty: DifficultyLevel
    encouragement: str

class AnalysisResult(BaseModel):
    score: float = Field(..., ge=0.0, le=100.0)
    passed: bool = Field(..., description="True if score > 70%")
    feedback: str
    remedial_plan: Optional[RemedialPlan] = None
    progression_plan: Optional[ProgressionPlan] = None
```

## Database Schema (SQLAlchemy)

*Brief outline for persistence*

- **Sessions**: `id`, `user_id`, `current_topic`, `created_at`
- **Quizzes**: `id`, `session_id`, `content_json` (stores the Quiz Pydantic dump)
- **Submissions**: `id`, `quiz_id`, `answers_json`, `score`, `analysis_json`
