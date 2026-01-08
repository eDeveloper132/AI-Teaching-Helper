import pytest
from unittest.mock import patch, MagicMock
from app.agents.designer import DesignerAgent, CurriculumOutline, ModuleOutline
from app import create_app


@patch('app.agents.base.OpenAI')
def test_designer_agent_generate(mock_openai_class):
    # Setup App Context with Mock Config
    class TestConfig:
        TESTING = True
        MONGO_URI = "mongodb://localhost:27017/test"
        OPENAI_API_KEY = "test-key"
        SECRET_KEY = "test-secret"

    with patch('flask_pymongo.PyMongo.init_app'):
        app = create_app(TestConfig)
        
        with app.app_context():
            # Mock the OpenAI response
            mock_client = MagicMock()
            mock_openai_class.return_value = mock_client
            
            mock_completion = MagicMock()
            mock_message = MagicMock()
            
            mock_outline = CurriculumOutline(
                topic="Python",
                difficulty="Beginner",
                modules=[
                    ModuleOutline(id="mod1", title="Intro", description="Desc 1"),
                    ModuleOutline(id="mod2", title="Adv", description="Desc 2")
                ]
            )
            
            mock_message.parsed = mock_outline
            mock_completion.choices = [MagicMock(message=mock_message)]
            mock_client.beta.chat.completions.parse.return_value = mock_completion
            
            agent = DesignerAgent()
            # Mock cache to avoid external dependencies
            with patch('app.agents.base.cache.get', return_value=None):
                with patch('app.agents.base.cache.set'):
                    with patch('app.agents.base.token_tracker.track_usage'):
                        result = agent.generate("Python", "Beginner")
    
    assert result.topic == "Python"
    assert len(result.modules) == 2
    assert result.modules[0].title == "Intro"
