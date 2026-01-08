from app.agents.base import BaseAgent
from app.schemas.adaptive import TopicExplanation, TeachingStyle
from app.prompts.system_prompts import (
    TEACHER_ANALOGY_PROMPT,
    TEACHER_SIMPLIFIED_PROMPT,
    TEACHER_SOCRATIC_PROMPT,
    TEACHER_DIRECT_PROMPT
)

class TeacherAgent(BaseAgent):
    def generate(self, topic: str, style: TeachingStyle = TeachingStyle.DIRECT) -> TopicExplanation:
        # Select the appropriate prompt based on teaching style
        if style == TeachingStyle.ANALOGY:
            system_prompt = TEACHER_ANALOGY_PROMPT
        elif style == TeachingStyle.SIMPLIFIED:
            system_prompt = TEACHER_SIMPLIFIED_PROMPT
        elif style == TeachingStyle.SOCRATIC:
            system_prompt = TEACHER_SOCRATIC_PROMPT
        else:  # DIRECT style
            system_prompt = TEACHER_DIRECT_PROMPT

        user_prompt = f"Explain {topic} in 100 words or less."
        return self.generate_response(system_prompt, user_prompt, TopicExplanation)
