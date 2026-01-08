import sys
from unittest.mock import MagicMock

# --- MOCK SETUP (Same as before) ---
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
        mock_parsed = response_format(topic="Mock", content="Content", style="Direct")
    elif name == 'Quiz':
        mock_parsed = response_format(
            topic="Mock", difficulty="Beginner",
            questions=[{"id": 1, "text": "Q1", "options": ["A","B","C","D"], "correct_answer_index": 0}, 
                       {"id": 2, "text": "Q2", "options": ["A","B","C","D"], "correct_answer_index": 0},
                       {"id": 3, "text": "Q3", "options": ["A","B","C","D"], "correct_answer_index": 0}]
        )
    mock_message.parsed = mock_parsed
    mock_choice.message = mock_message
    mock_response.choices = [mock_choice]
    return mock_response

mock_completions.parse.side_effect = mock_parse
BaseAgent.get_client = lambda self: mock_client

mock_collection = MagicMock()
import app.models.mongo as mongo_models
mongo_models.get_session_collection = lambda: mock_collection
mongo_models.get_quiz_collection = lambda: mock_collection
# --- END MOCK SETUP ---

from app import create_app

class DebugConfig:
    TESTING = True
    OPENAI_API_KEY = "sk-mock"
    MONGO_URI = "mongodb://mock-host/mock-db"

app = create_app(DebugConfig)

with app.test_client() as client:
    print("Testing /api/learn...")
    try:
        resp = client.post('/api/learn', json={"topic": "Photosynthesis"})
        print(f"Status: {resp.status_code}")
        print(f"Response: {resp.get_data(as_text=True)}")
    except Exception as e:
        import traceback
        traceback.print_exc()