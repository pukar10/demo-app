from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"name": "demo-app"}


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version_defaults(monkeypatch) -> None:
    for name in ("APP_VERSION", "COMMIT_SHA", "DEPLOYMENT_ENVIRONMENT"):
        monkeypatch.delenv(name, raising=False)

    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
        "version": "dev",
        "commit_sha": "unknown",
        "environment": "local",
    }


def test_version_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_VERSION", "1.2.3")
    monkeypatch.setenv("COMMIT_SHA", "abc123")
    monkeypatch.setenv("DEPLOYMENT_ENVIRONMENT", "staging")

    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
        "version": "1.2.3",
        "commit_sha": "abc123",
        "environment": "staging",
    }
