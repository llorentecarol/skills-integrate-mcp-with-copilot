from copy import deepcopy

from fastapi.testclient import TestClient

from src.app import app, activities, tokens

client = TestClient(app)
_initial_activities = deepcopy(activities)


def reset_state():
    activities.clear()
    activities.update(deepcopy(_initial_activities))
    tokens.clear()


def login(username: str, password: str) -> str:
    response = client.post(
        "/auth/login",
        json={"username": username, "password": password},
    )
    assert response.status_code == 200
    return response.json()["access_token"]


def test_signup_requires_authentication():
    reset_state()
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "student@mergington.edu"},
    )
    assert response.status_code == 401


def test_student_cannot_signup_other_student():
    reset_state()
    token = login("student@mergington.edu", "student123")

    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "other-student@mergington.edu"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 403


def test_teacher_can_unregister_student():
    reset_state()
    token = login("teacher@mergington.edu", "teacher123")

    response = client.delete(
        "/activities/Chess%20Club/unregister",
        params={"email": "michael@mergington.edu"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
