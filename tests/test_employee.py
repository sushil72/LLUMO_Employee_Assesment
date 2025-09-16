import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import employees_collection

client = TestClient(app)

@pytest.fixture(autouse=True)
def cleanup_db():
    employees_collection.delete_many({})  # Clean before each test

def test_create_employee():
    response = client.post("/employees", json={
        "employee_id": "E123",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 75000,
        "joining_date": "2023-01-15",
        "skills": ["Python", "MongoDB"]
    })
    assert response.status_code == 200
    assert "message" in response.json()

def test_get_employee():
    # First create
    client.post("/employees", json={
        "employee_id": "E123",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 75000,
        "joining_date": "2023-01-15",
        "skills": ["Python"]
    })
    response = client.get("/employees/E123")
    assert response.status_code == 200
    assert response.json()["employee_id"] == "E123"

# Add more tests for update, delete, queries...