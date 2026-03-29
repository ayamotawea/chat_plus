"""Integration tests for service health endpoints."""

from http import HTTPStatus

from fastapi.testclient import TestClient


def test_get_health_returns_expected_payload(client: TestClient) -> None:
    """`GET /health` should return the service status payload."""

    response = client.get("/health")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "status": "ok",
        "version": "0.1.0",
    }
