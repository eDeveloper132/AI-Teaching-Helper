import pytest
from app import create_app
from unittest.mock import MagicMock
# from app.services import get_openai_client # No longer exists

@pytest.fixture
def app():
    # Configure app for testing
    app = create_app()
    app.config.update({
        "TESTING": True,
        "OPENAI_API_KEY": "sk-test-key",
        "MONGO_URI": "mongodb://mock-db/test"
    })
    
    # Mock PyMongo
    mock_mongo = MagicMock()
    app.extensions['pymongo'] = mock_mongo
    
    # Mock collections
    mock_db = MagicMock()
    mock_mongo.db = mock_db
    
    # Mock insert_one
    mock_db.sessions.insert_one.return_value = None
    mock_db.submissions.insert_one.return_value = None
    
    # Mock find_one for session retrieval
    def side_effect_find_one(query):
        return {
            'session_id': query.get('session_id'),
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
    
    mock_db.sessions.find_one.side_effect = side_effect_find_one
    
    yield app

@pytest.fixture(autouse=True)
def mock_mongo_collections(monkeypatch):
    mock_sessions = MagicMock()
    mock_sessions.insert_one.return_value = None
    
    mock_sessions.find_one.return_value = {
        'session_id': 'test-session-id',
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

    monkeypatch.setattr("app.models.mongo.get_session_collection", lambda: mock_sessions)
    monkeypatch.setattr("app.models.mongo.get_quiz_collection", lambda: MagicMock())
    monkeypatch.setattr("app.models.mongo.get_submission_collection", lambda: MagicMock())


@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def runner(app):
    return app.test_cli_runner()

@pytest.fixture
def mock_openai(monkeypatch):
    """Mocks the OpenAI client and its response parsing"""
    mock_client = MagicMock()
    
    # Mock the chain: client.beta.chat.completions.parse
    mock_completions = MagicMock()
    mock_client.beta.chat.completions = mock_completions
    
    def mock_parse(**kwargs):
        response_format = kwargs.get('response_format')
        name = response_format.__name__
        
        mock_response = MagicMock()
        mock_choice = MagicMock()
        mock_message = MagicMock()
        
        # Handle both Explanation and TopicExplanation alias
        if name in ['Explanation', 'TopicExplanation']:
            mock_parsed = response_format(
                topic=kwargs.get('messages')[1]['content'].replace("Explain ", ""),
                content="This is a mocked explanation.",
                style="Direct"
            )
        elif name == 'Quiz':
            mock_parsed = response_format(
                topic="Mock Topic",
                difficulty="Beginner",
                questions=[
                    {"id": 1, "text": "Q1", "options": ["A", "B", "C", "D"], "correct_answer_index": 0},
                    {"id": 2, "text": "Q2", "options": ["A", "B", "C", "D"], "correct_answer_index": 1},
                    {"id": 3, "text": "Q3", "options": ["A", "B", "C", "D"], "correct_answer_index": 2},
                ]
            )
        # Handle both AnalysisResult and GapAnalysis alias
        elif name in ['AnalysisResult', 'GapAnalysis']:
            mock_parsed = response_format(
                score=100.0,
                passed=True,
                feedback="Mock feedback: Great job!",
                progression_plan={
                    "next_topic": "Advanced Mock Topic",
                    "next_difficulty": "Intermediate",
                    "encouragement": "Keep going!"
                }
            )
        else:
            mock_parsed = None

        mock_message.parsed = mock_parsed
        mock_choice.message = mock_message
        mock_response.choices = [mock_choice]
        
        return mock_response

    mock_completions.parse.side_effect = mock_parse
    
    # Monkeypatch BaseAgent.get_client to return our mock
    from app.agents.base import BaseAgent
    monkeypatch.setattr(BaseAgent, "get_client", lambda self: mock_client)
    
    return mock_client