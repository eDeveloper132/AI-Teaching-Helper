import pytest
from app.schemas.adaptive import DifficultyLevel

def test_learn_flow(client, mock_openai):
    # 1. Teach & Test
    response = client.post('/api/learn', json={'topic': 'Photosynthesis'})
    assert response.status_code == 200
    data = response.json
    
    assert 'session_id' in data
    assert 'explanation' in data
    assert 'quiz' in data
    assert data['explanation']['content'] == "This is a mocked explanation."
    assert len(data['quiz']['questions']) == 3
    
    session_id = data['session_id']
    
    # 2. Analyze (Submit Correct Answers)
    answers = [
        {"question_id": 1, "selected_option_index": 0},
        {"question_id": 2, "selected_option_index": 1},
        {"question_id": 3, "selected_option_index": 2}
    ]
    
    response = client.post('/api/submit', json={
        'session_id': session_id,
        'answers': answers
    })
    
    assert response.status_code == 200
    result = response.json
    
    assert result['score'] == 100.0
    assert result['passed'] is True
    assert 'progression_plan' in result
