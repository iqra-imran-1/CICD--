from fastapi.testclient import TestClient

from main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task():
    payload = {"title": "Finish CI/CD assignment", "done": False}

    response = client.post("/tasks", json=payload)

    assert response.status_code == 201
    assert response.json() == payload


def test_get_tasks_grows_after_create():
    initial_response = client.get("/tasks")
    initial_tasks = initial_response.json()

    create_response = client.post("/tasks", json={"title": "Write tests"})
    updated_response = client.get("/tasks")
    updated_tasks = updated_response.json()

    assert initial_response.status_code == 200
    assert isinstance(initial_tasks, list)
    assert create_response.status_code == 201
    assert updated_response.status_code == 200
    assert len(updated_tasks) == len(initial_tasks) + 1
    assert updated_tasks[-1] == {"title": "Write tests", "done": False}


def test_create_task_empty_title_fails():
    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 400
    assert response.json()["detail"] == "Title cannot be empty"


def test_create_task_missing_title_fails_validation():
    response = client.post("/tasks", json={"done": False})

    assert response.status_code == 422
