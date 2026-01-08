import pytest
from app import create_app, mongo

from unittest.mock import patch, MagicMock
import pytest
from app import create_app

@pytest.fixture
def app():
    class TestConfig:
        TESTING = True
        MONGO_URI = "mongodb://localhost:27017/eduloop_test" # Local URI to avoid DNS
        SECRET_KEY = "test-key"
        OPENAI_API_KEY = "mock-key"

    # Mock MongoDB before app creation to prevent init_app from failing
    with patch('flask_pymongo.PyMongo.init_app'):
        app = create_app(TestConfig)
        yield app

@pytest.fixture
def client(app):
    return app.test_client()

def test_protected_route_anonymous(client):
    # Try to access learn endpoint without login
    response = client.post('/api/learn', json={'topic': 'Python'})
    assert response.status_code == 401

@patch('app.routes.learn_routes.tutor_agent')
@patch('app.routes.learn_routes.examiner_agent')
@patch('app.models.user.User.get')
@patch('app.models.user.User.find_by_email')
def test_protected_route_authenticated(mock_find, mock_get, mock_examiner, mock_tutor, client):
    # Mock User
    mock_user = MagicMock()
    mock_user.id = "123"
    mock_user.is_authenticated = True
    mock_user.is_active = True
    mock_user.is_anonymous = False
    mock_user.get_id.return_value = "123"
    
    mock_get.return_value = mock_user
    mock_find.return_value = mock_user

    # Mock agent responses
    mock_tutor.generate.return_value = MagicMock(content="Mocked explanation", topic="Python", style="Direct", model_dump=lambda: {"content": "Mocked explanation", "topic": "Python", "style": "Direct"})
    mock_examiner.generate.return_value = MagicMock(model_dump=lambda: {"topic": "Python", "questions": []})

    # Mock DB insertion in learn_routes
    with patch('app.routes.learn_routes.get_session_collection') as mock_coll:
        mock_coll.return_value.insert_one.return_value = None
        
        # Login
        client.post('/api/auth/login', json={
            'email': 'protected@example.com',
            'password': 'password123'
        })
        
        response = client.post('/api/learn', json={'topic': 'Python'})
        assert response.status_code == 200
