import pytest
from app import create_app, mongo
from app.models.user import User

@pytest.fixture
def app():
    class TestConfig:
        TESTING = True
        MONGO_URI = "mongodb+srv://ilyas:0336Ilyas111@clusterbidm.dabqxpp.mongodb.net/eduloop_test?appName=ClusterBidm"
        SECRET_KEY = "test-key"
        OPENAI_API_KEY = "mock-key"

    app = create_app(TestConfig)
    
    with app.app_context():
        # Clear users before test
        mongo.db.users.delete_many({})
        yield app

@pytest.fixture
def client(app):
    return app.test_client()

def test_registration(client):
    response = client.post('/api/auth/register', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert response.status_code == 201
    assert b'User created successfully' in response.data
    
    # Check if user exists in DB
    user = User.find_by_email('test@example.com')
    assert user is not None
    assert user.email == 'test@example.com'

def test_duplicate_registration(client):
    client.post('/api/auth/register', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    response = client.post('/api/auth/register', json={
        'email': 'test@example.com',
        'password': 'password456'
    })
    assert response.status_code == 400
    assert b'Email already exists' in response.data

def test_login_logout(client):
    # Register
    client.post('/api/auth/register', json={
        'email': 'login@example.com',
        'password': 'password123'
    })
    
    # Login
    response = client.post('/api/auth/login', json={
        'email': 'login@example.com',
        'password': 'password123'
    })
    assert response.status_code == 200
    assert b'Login successful' in response.data
    
    # Logout
    response = client.post('/api/auth/logout')
    assert response.status_code == 200
    assert b'Logged out' in response.data

def test_login_invalid_credentials(client):
    client.post('/api/auth/register', json={
        'email': 'invalid@example.com',
        'password': 'password123'
    })
    
    response = client.post('/api/auth/login', json={
        'email': 'invalid@example.com',
        'password': 'wrongpassword'
    })
    assert response.status_code == 401
    assert b'Invalid email or password' in response.data
