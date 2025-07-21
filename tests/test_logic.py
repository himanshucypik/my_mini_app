from src.my_mini_app.core.logic import add

def test_add():
    assert add(2, 3) == 5
print(add(3, 4))
print(add(3, 4))

from fastapi.testclient import TestClient
from src.my_mini_app.main import app

client = TestClient(app)

def test_add_endpoint():
    response = client.post("/add", json={"name": "Test", "price": 100, "tax": 20})
    assert response.status_code == 200
    assert response.json()["total"] == 120
