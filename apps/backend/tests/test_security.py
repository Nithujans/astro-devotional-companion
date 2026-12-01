import json
from unittest.mock import AsyncMock
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import Settings
from app.main import create_app

ORIGIN = "https://viewer.example"
LIVE = "/api/v1/health/live"


@pytest.fixture
def settings_env(monkeypatch):
    monkeypatch.setenv("POSTGRES_USER", "synthetic")
    monkeypatch.setenv("POSTGRES_PASSWORD", "synthetic")
    monkeypatch.setenv("POSTGRES_DB", "synthetic")
    monkeypatch.delenv("CORS_ALLOWED_ORIGINS", raising=False)


@pytest.fixture
def client(settings_env, monkeypatch):
    monkeypatch.setenv(
        "CORS_ALLOWED_ORIGINS", json.dumps([ORIGIN, "http://localhost:3000"])
    )
    api = create_app(
        Settings(), AsyncMock(return_value=True), AsyncMock(return_value=False)
    )

    @api.post("/test/body")
    async def body(payload: list[int]):
        return payload

    @api.get("/test/failure")
    async def failure():
        raise RuntimeError("private-test-marker")

    with TestClient(api) as client:
        yield client


def security(response):
    h = response.headers
    assert h["x-content-type-options"] == "nosniff"
    assert h["referrer-policy"] == "no-referrer"
    assert h["x-frame-options"] == "DENY"
    assert (
        h["content-security-policy"]
        == "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
    )
    assert "strict-transport-security" not in h
    assert "access-control-allow-credentials" not in h
    assert UUID(h["x-request-id"]).version == 4


def test_default_closed(settings_env):
    with TestClient(create_app(Settings())) as client:
        response = client.get(
            LIVE, headers={"Origin": ORIGIN, "X-Forwarded-Proto": "https"}
        )
        assert "access-control-allow-origin" not in response.headers
        security(response)


@pytest.mark.parametrize(
    "bad",
    [
        "*",
        "null",
        "https://*.example",
        "https://user:pass@host",
        "file://host",
        "https://host/path",
        "https://host?query",
        "https://host#fragment",
    ],
)
def test_invalid_configuration(settings_env, monkeypatch, bad):
    monkeypatch.setenv("CORS_ALLOWED_ORIGINS", json.dumps([bad]))
    with pytest.raises(ValidationError):
        Settings()


@pytest.mark.parametrize(
    "origin,allowed",
    [
        (ORIGIN, True),
        ("http://localhost:3000", True),
        ("https://viewer.example.other", False),
        ("null", False),
    ],
)
def test_origin(client, origin, allowed):
    response = client.get(
        LIVE, headers={"Origin": origin, "Cookie": "session=synthetic"}
    )
    assert response.json() == {"status": "alive"}
    security(response)
    assert response.headers.get("access-control-allow-origin") == (
        origin if allowed else None
    )
    if allowed:
        assert "Origin" in response.headers["vary"]
        assert response.headers["access-control-expose-headers"] == "X-Request-ID"


@pytest.mark.parametrize(
    "origin,method,header,status",
    [
        (ORIGIN, "GET", "Content-Type", 200),
        (ORIGIN, "POST", "Content-Type", 400),
        (ORIGIN, "DELETE", "Accept", 400),
        (ORIGIN, "GET", "Authorization", 400),
        (ORIGIN, "GET", "X-Custom", 400),
        ("https://other.example", "GET", "Accept", 400),
    ],
)
def test_preflight(client, origin, method, header, status):
    response = client.options(
        LIVE,
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": method,
            "Access-Control-Request-Headers": header,
        },
    )
    security(response)
    assert response.status_code == status
    assert response.headers["access-control-allow-methods"] == "GET"
    assert (
        "authorization" not in response.headers["access-control-allow-headers"].lower()
    )
    assert response.headers.get("access-control-allow-origin") == (
        origin if origin == ORIGIN else None
    )
    if status == 400:
        error = response.json()["error"]
        assert error["code"] == "BAD_REQUEST"
        assert error["request_id"] == response.headers["x-request-id"]


@pytest.mark.parametrize(
    "method,path,body,status",
    [
        ("GET", LIVE, None, 200),
        ("POST", "/test/body", b"[", 400),
        ("GET", "/absent", None, 404),
        ("POST", LIVE, None, 405),
        ("POST", "/test/body", b"{}", 422),
        ("GET", "/test/failure", None, 500),
        ("GET", "/api/v1/health/ready", None, 503),
    ],
)
def test_response_coverage(client, method, path, body, status, caplog):
    response = client.request(
        method,
        path,
        content=body,
        headers={"Origin": ORIGIN, "Content-Type": "application/json"},
    )
    assert response.status_code == status
    security(response)
    assert response.headers["access-control-allow-origin"] == ORIGIN
    data = response.json()
    if status == 503:
        assert data == {
            "status": "not_ready",
            "checks": {"postgresql": "up", "redis": "down"},
        }
    elif status >= 400:
        assert data["error"]["request_id"] == response.headers["x-request-id"]
    assert "private-test-marker" not in response.text + caplog.text


@pytest.mark.parametrize("path", ["/docs", "/redoc", "/docs/oauth2-redirect"])
def test_development_docs(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    policy = response.headers["content-security-policy"]
    assert "https://cdn.jsdelivr.net" in policy and "frame-ancestors 'none'" in policy
