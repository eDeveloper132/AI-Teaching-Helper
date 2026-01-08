from app.agents.base import BaseAgent
from app.schemas.adaptive import Quiz, DifficultyLevel
from app.prompts.system_prompts import EXAMINER_BASE_PROMPT

class ExaminerAgent(BaseAgent):
    def generate(self, topic: str, explanation_content: str, difficulty: DifficultyLevel = DifficultyLevel.BEGINNER) -> Quiz:
        # Format the prompt with the difficulty level
        system_prompt = EXAMINER_BASE_PROMPT.format(difficulty=difficulty)

        # Truncate explanation if too long to reduce token usage
        max_explanation_length = 1000  # Adjust based on typical explanation length
        if len(explanation_content) > max_explanation_length:
            explanation_content = explanation_content[:max_explanation_length] + "... [truncated]"

        user_prompt = f"Topic: {topic}\nExplanation: {explanation_content}\nCreate 3 MCQs with 4 options each."
        return self.generate_response(system_prompt, user_prompt, Quiz)
