from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ModuleSchema(BaseModel):
    id: str
    title: str
    description: str
    status: str = Field(default='locked', pattern='^(locked|unlocked|completed)$')
    score: Optional[float] = None
    session_id: Optional[str] = None

class CurriculumSchema(BaseModel):
    id: Optional[str] = Field(alias='_id', default=None)
    user_id: str
    topic: str
    difficulty: str = Field(pattern='^(Beginner|Intermediate|Advanced)$')
    modules: List[ModuleSchema]
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
