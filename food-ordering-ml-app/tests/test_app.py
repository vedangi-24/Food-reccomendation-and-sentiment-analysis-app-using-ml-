import pytest
from app import app
import sys
sys.path.insert(0, './food-ordering-ml-app')

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'FoodieHub' in rv.data

def test_api_foods(client):
    rv = client.get('/api/foods')
    assert rv.status_code == 200
    assert 'food_name' in rv.json[0]

def test_recommend(client):
    rv = client.get('/api/recommend/0')
    assert rv.status_code == 200
    assert 'recommendations' in rv.json

