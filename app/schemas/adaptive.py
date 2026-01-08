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
    questions: List[Question] = Field(..., min_length=1, description="List of questions")

class UserAnswer(BaseModel):
    question_id: int
    selected_option_index: int

class QuizSubmission(BaseModel):
    session_id: str = Field(..., description="Reference to the generated quiz session")
    answers: List[UserAnswer]

class TeachingStyle(str, Enum):
    ANALOGY = "Analogy"
    SIMPLIFIED = "Simplified"
    SOCRATIC = "Socratic"
    DIRECT = "Direct"

class TopicExplanation(BaseModel):
    topic: str
    content: str = Field(..., description="Concise explanation of the topic")
    style: TeachingStyle = Field(default=TeachingStyle.DIRECT)

# Alias for backward compatibility if needed, or just use TopicExplanation
Explanation = TopicExplanation

class RemedialPlan(BaseModel):
    weak_concepts: List[str] = Field(..., description="List of specific concepts the user missed")
    suggested_style: TeachingStyle = Field(..., description="Recommended style for re-teaching")
    remedial_explanation: str = Field(..., description="The re-generated explanation based on this plan")

class ProgressionPlan(BaseModel):
    next_topic: str = Field(..., description="Suggestion for the next topic")
    next_difficulty: DifficultyLevel
    encouragement: str

class GapAnalysis(BaseModel):
    score: float = Field(..., ge=0.0, le=100.0)
    passed: bool = Field(..., description="True if score > 70%")
    feedback: str
    remedial_plan: Optional[RemedialPlan] = None
    progression_plan: Optional[ProgressionPlan] = None

# Alias
AnalysisResult = GapAnalysis
