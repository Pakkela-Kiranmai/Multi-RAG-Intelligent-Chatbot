
from fastapi.testclient import TestClient

from backend.api import app

client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["message"] == (
        "Multi-RAG Chatbot API is running!"
    )


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_empty_question():

    response = client.post(
        "/chat",
        json={
            "question": "   ",
            "thread_id": "test_user"
        }
    )

    assert response.status_code == 422


def test_valid_question():

    response = client.post(
        "/chat",
        json={
            "question": "How many casual leaves do employees receive?",
            "thread_id": "api_test_user"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == (
        "How many casual leaves do employees receive?"
    )

    assert "12" in data["answer"]

    assert data["thread_id"] == "api_test_user"
