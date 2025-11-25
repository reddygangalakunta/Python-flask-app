import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_add_todo(client):
    response = client.post('/api/todos', 
                          json={'task': 'Test task'})
    assert response.status_code == 201
    data = response.get_json()
    assert data['task'] == 'Test task'

def test_get_todos(client):
    response = client.get('/api/todos')
    assert response.status_code == 200
