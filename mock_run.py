import os
import sys
from unittest.mock import MagicMock

# 1. Mock OpenAI before importing app modules
# We need to ensure app.agents.base is imported so we can patch it
from app.agents.base import BaseAgent

mock_client = MagicMock()
mock_completions = MagicMock()
mock_client.beta.chat.completions = mock_completions

def mock_parse(**kwargs):
    response_format = kwargs.get('response_format')
    name = response_format.__name__
    
    mock_response = MagicMock()
    mock_choice = MagicMock()
    mock_message = MagicMock()
    
    if name in ['Explanation', 'TopicExplanation']:
        mock_parsed = response_format(
            topic="Mock Topic",
            content="This is a simulated explanation for demo purposes.",
            style="Direct"
        )
    elif name == 'Quiz':
        mock_parsed = response_format(
            topic="Mock Topic",
            difficulty="Beginner",
            questions=[
                {"id": 1, "text": "Demo Q1", "options": ["A", "B", "C", "D"], "correct_answer_index": 0},
                {"id": 2, "text": "Demo Q2", "options": ["A", "B", "C", "D"], "correct_answer_index": 1},
                {"id": 3, "text": "Demo Q3", "options": ["A", "B", "C", "D"], "correct_answer_index": 2},
            ]
        )
    elif name in ['AnalysisResult', 'GapAnalysis']:
        mock_parsed = response_format(
            score=100.0,
            passed=True,
            feedback="Demo feedback: Excellent!",
            progression_plan={
                "next_topic": "Next Demo Topic",
                "next_difficulty": "Intermediate",
                "encouragement": "Good luck!"
            }
        )
    else:
        mock_parsed = None

    mock_message.parsed = mock_parsed
    mock_choice.message = mock_message
    mock_response.choices = [mock_choice]
    return mock_response

mock_completions.parse.side_effect = mock_parse
BaseAgent.get_client = lambda self: mock_client

# 2. Mock MongoDB before creating app
# Prepare the mock collection
mock_collection = MagicMock()
mock_collection.find_one.return_value = {
    'session_id': 'mock-session-id',
    'topic': 'Mock Topic',
    'explanation': {'topic': 'Mock Topic', 'content': 'Mock content', 'style': 'Direct'},
    'quiz': {
        'topic': 'Mock Topic',
        'difficulty': 'Beginner',
        'questions': [
            {"id": 1, "text": "Q1", "options": ["A", "B", "C", "D"], "correct_answer_index": 0},
            {"id": 2, "text": "Q2", "options": ["A", "B", "C", "D"], "correct_answer_index": 1},
            {"id": 3, "text": "Q3", "options": ["A", "B", "C", "D"], "correct_answer_index": 2},
        ]
    }
}

# Patch the models module directly
# This ensures that when learn_routes imports from here, it gets the mocked functions
import app.models.mongo as mongo_models
mongo_models.get_session_collection = lambda: mock_collection
mongo_models.get_quiz_collection = lambda: mock_collection
mongo_models.get_submission_collection = lambda: mock_collection

# 3. Create App
from app import create_app

class MockConfig:
    OPENAI_API_KEY = "sk-mock-key"
    MONGO_URI = "mongodb://mock-host/mock-db"
    SECRET_KEY = "mock-secret"
    TESTING = True # Helpful for debug

app = create_app(MockConfig)

if __name__ == "__main__":
    print("Starting EduLoop AI in MOCK/DEMO MODE")
    print("   - OpenAI API: Mocked (No cost)")
    print("   - MongoDB: Mocked (No DB required)")
    print("="*50 + "\n")
    app.run(debug=True, port=5000, use_reloader=False)