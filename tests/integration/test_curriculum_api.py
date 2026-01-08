import pytest
from unittest.mock import patch, MagicMock
from app import create_app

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

@patch('app.routes.curriculum.designer_agent')
@patch('app.models.user.User.get')
def test_generate_curriculum(mock_user_get, mock_designer, client):
    # Mock User
    mock_user = MagicMock()
    mock_user.id = "user123"
    mock_user.is_authenticated = True
    mock_user_get.return_value = mock_user

    # Mock Designer Agent
    from app.agents.designer import CurriculumOutline, ModuleOutline
    mock_designer.generate.return_value = CurriculumOutline(
        topic="Testing",
        difficulty="Beginner",
        modules=[
            ModuleOutline(id="m1", title="Mod 1", description="D1")
        ]
    )

    # Mock MongoDB
    with patch('app.routes.curriculum.get_curriculum_collection') as mock_coll:
        mock_coll.return_value.insert_one.return_value = MagicMock(inserted_id="curr123")
        
        # Login
        with client.session_transaction() as sess:
            sess['_user_id'] = "user123"

        response = client.post('/api/curriculum/generate', json={
            'topic': 'Testing',
            'difficulty': 'Beginner'
        })
        
        assert response.status_code == 201
        data = response.get_json()
        assert data['topic'] == 'Testing'
        assert len(data['modules']) == 1
        assert data['modules'][0]['status'] == 'unlocked'
