from typing import List
from pydantic import BaseModel
from .base import BaseAgent

class ModuleOutline(BaseModel):
    id: str
    title: str
    description: str

class CurriculumOutline(BaseModel):
    topic: str
    difficulty: str
    modules: List[ModuleOutline]

class DesignerAgent(BaseAgent):
    def generate(self, topic: str, difficulty: str = "Beginner") -> CurriculumOutline:
        system_prompt = (
            "You are an expert Educational Course Designer. Your task is to break down a high-level learning topic "
            "into a logical, sequential path of 3 to 5 modules. Each module should build on the previous one. "
            "Provide a unique 'id' (e.g., 'mod1', 'mod2'), a clear title, and a brief description for each module. "
            f"The target audience is at the '{difficulty}' level."
        )
        
        user_prompt = f"Create a curriculum for the topic: '{topic}' at the '{difficulty}' level."
        
        return self.generate_response(system_prompt, user_prompt, CurriculumOutline)
