from unittest.mock import MagicMock

import pytest

import app as notes_app


@pytest.fixture
def client():
    notes_app.app.config["TESTING"] = True
    with notes_app.app.test_client() as test_client:
        yield test_client


def mock_database(monkeypatch, fetchone=None, fetchall=None):
    connection = MagicMock()
    cursor = MagicMock()

    connection.__enter__.return_value = connection
    connection.cursor.return_value.__enter__.return_value = cursor

    cursor.fetchone.return_value = fetchone
    cursor.fetchall.return_value = fetchall

    monkeypatch.setattr(
        notes_app,
        "get_connection",
        lambda: connection
    )


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == (
        "Welcome to DevDeploy Notes App!"
    )


def test_health_endpoint(client, monkeypatch):
    mock_database(monkeypatch)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "ok",
        "database": "connected"
    }


def test_get_notes(client, monkeypatch):
    mock_database(
        monkeypatch,
        fetchall=[
            {
                "id": 1,
                "content": "Test note",
                "created_at": "2026-12-20"
            }
        ]
    )

    response = client.get("/notes")

    assert response.status_code == 200
    assert response.get_json()["notes"][0]["content"] == "Test note"


def test_create_note(client, monkeypatch):
    mock_database(
        monkeypatch,
        fetchone={
            "id": 1,
            "content": "My test note",
            "created_at": "2026-12-20"
        }
    )

    response = client.post(
        "/notes",
        json={"content": "My test note"}
    )

    assert response.status_code == 201
    assert response.get_json()["note"]["content"] == "My test note"


@pytest.mark.parametrize(
    "payload",
    [
        {"content": ""},
        {"content": "   "},
        {},
    ]
)
def test_reject_invalid_note(client, payload):
    response = client.post("/notes", json=payload)

    assert response.status_code == 400
    assert response.get_json()["error"] == "Note content is required."




def test_health_checks_database_connection(client, monkeypatch):
    connection = MagicMock()
    cursor = MagicMock()

    connection.__enter__.return_value = connection
    connection.cursor.return_value.__enter__.return_value = cursor

    monkeypatch.setattr(
        notes_app,
        "get_connection",
        lambda: connection
    )

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "ok",
        "database": "connected"
    }
    cursor.execute.assert_called_once_with("SELECT 1")


def test_health_reports_database_unavailable(client, monkeypatch):
    monkeypatch.setattr(
        notes_app,
        "get_connection",
        lambda: (_ for _ in ()).throw(
            notes_app.psycopg.OperationalError("Database unavailable")
        )
    )

    response = client.get("/health")

    assert response.status_code == 503
    assert response.get_json() == {
        "status": "error",
        "database": "unavailable"
    }
