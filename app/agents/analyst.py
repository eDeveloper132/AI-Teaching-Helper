from app.agents.base import BaseAgent
from app.schemas.adaptive import GapAnalysis, Quiz, QuizSubmission
from app.prompts.system_prompts import ANALYST_FEEDBACK_PROMPT

class AnalystAgent(BaseAgent):
    def generate(self, quiz: Quiz, submission: QuizSubmission) -> GapAnalysis:
        # Deterministic scoring
        correct_count = 0
        total_questions = len(quiz.questions)

        for user_ans in submission.answers:
            question = next((q for q in quiz.questions if q.id == user_ans.question_id), None)
            if question and question.correct_answer_index == user_ans.selected_option_index:
                correct_count += 1

        score = (correct_count / total_questions) * 100.0 if total_questions > 0 else 0.0
        passed = score >= 70.0

        # Format the prompt with the score and pass status
        status = "passed" if passed else "did not pass"
        system_prompt = ANALYST_FEEDBACK_PROMPT.format(score=score, status=status)

        # Only send essential information to reduce token usage
        user_context = (
            f"Topic: {quiz.topic}. "
            f"Correct answers: {[q.correct_answer_index for q in quiz.questions]}. "
            f"User answers: {[a.selected_option_index for a in submission.answers]}."
        )

        result = self.generate_response(system_prompt, user_context, GapAnalysis)

        # Enforce deterministic score
        result.score = score
        result.passed = passed

        return result
