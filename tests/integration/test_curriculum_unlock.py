import pytest
from unittest.mock import patch, MagicMock
from app import create_app
from bson import ObjectId

@pytest.fixture
def app():
    class TestConfig:
        TESTING = True
        MONGO_URI = "mongodb://localhost:27017/test"
        OPENAI_API_KEY = "test-key"
        SECRET_KEY = "test-secret"

    with patch('flask_pymongo.PyMongo.init_app'):
        app = create_app(TestConfig)
        yield app

@pytest.fixture
def client(app):
    return app.test_client()

@patch('app.models.user.User.get')
@patch('app.routes.learn_routes.analyst_agent')
@patch('app.routes.learn_routes.get_session_collection')
@patch('app.routes.learn_routes.get_submission_collection')
@patch('app.routes.learn_routes.find_curriculum_by_id')
@patch('app.routes.learn_routes.update_module_status')
def test_module_unlock_flow(mock_update, mock_find, mock_sub_coll, mock_sess_coll, mock_analyst, mock_user_get, client):
    # Mock User
    mock_user = MagicMock()
    mock_user.id = "user123"
    mock_user.is_authenticated = True
    mock_user_get.return_value = mock_user

    # Mock Session
    mock_sess_coll.return_value.find_one.return_value = {
        'session_id': 'sess123',
        'user_id': 'user123',
        'curriculum_id': 'curr123',
        'module_id': 'mod1',
        'topic': 'Python',
        'quiz': {
            'topic': 'Python',
            'difficulty': 'Beginner',
            'questions': [
                {'id': 1, 'text': 'Q1', 'options': ['A', 'B', 'C', 'D'], 'correct_answer_index': 0},
                {'id': 2, 'text': 'Q2', 'options': ['A', 'B', 'C', 'D'], 'correct_answer_index': 0},
                {'id': 3, 'text': 'Q3', 'options': ['A', 'B', 'C', 'D'], 'correct_answer_index': 0}
            ]
        }
    }

    # Mock Analyst Agent (Passed)
    mock_analyst.generate.return_value = MagicMock(passed=True, score=90.0, model_dump=lambda: {'passed': True, 'score': 90.0})

    # Mock Curriculum State
    mock_find.return_value = {
        '_id': ObjectId(),
        'modules': [
            {'id': 'mod1', 'status': 'unlocked'},
            {'id': 'mod2', 'status': 'locked'}
        ]
    }

    # Login
    with client.session_transaction() as sess:
        sess['_user_id'] = "user123"

    # Submit Quiz
    response = client.post('/api/submit', json={
        'session_id': 'sess123',
        'answers': []
    })

    assert response.status_code == 200
    # Check if update_module_status was called for mod1 (completed) and mod2 (unlocked)
    assert mock_update.call_count >= 2
    # Verify mod1 marked completed
    mock_update.assert_any_call('curr123', 'mod1', 'completed', score=90.0, session_id='sess123')
    # Verify mod2 unlocked
    mock_update.assert_any_call('curr123', 'mod2', 'unlocked')
