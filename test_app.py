import pytest
from app import app
 
@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
 
def test_home_status(client):
    response = client.get("/")
    assert response.status_code == 200
 
def test_home_content(client):
    response = client.get("/")
    assert b"Welcome to GitHub Actions CI/CD Tech Talk!" in response.data
 
def test_health_status(client):
    response = client.get("/health")
    assert response.status_code == 200
 
def test_health_response(client):
    response = client.get("/health")
    assert response.json == {"status": "healthy"}
 
def test_invalid_route(client):
    response = client.get("/invalid")
    assert response.status_code == 404
