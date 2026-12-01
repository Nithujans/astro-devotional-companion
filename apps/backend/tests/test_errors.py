import asyncio
import json
import socket
import threading
import time
from unittest.mock import AsyncMock
from uuid import UUID, uuid4

import httpx2
import pytest
import uvicorn
from fastapi import HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

from app.config import Settings
from app.main import create_app
from app.request_context import request_context


class Example(BaseModel):
    count: int = Field(ge=1, le=10)
    label: str = Field(min_length=1, max_length=50)


PRIVATE = "postgresql://example:synthetic-private@invalid/db"


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setenv("POSTGRES_DB", "synthetic")
    monkeypatch.setenv("POSTGRES_USER", "synthetic")
    monkeypatch.setenv("POSTGRES_PASSWORD", "fake-password-123")
    api = create_app(
        Settings(), AsyncMock(return_value=True), AsyncMock(return_value=False)
    )

    @api.post("/test/input")
    async def validate(example: Example):
        return {"accepted": True}

    @api.get("/test/expected/{status}")
    async def expected(status: int):
        raise HTTPException(status, detail=PRIVATE, headers={"X-Private": PRIVATE})

    @api.get("/test/unexpected")
    async def unexpected():
        raise ValueError(PRIVATE + " /internal/private.py")

    @api.get("/test/context")
    async def context():
        before = request_context.get()[0]
        await asyncio.sleep(0.01)
        return [before, request_context.get()[0]]

    return api


@pytest.fixture
def client(app):
    with TestClient(app) as client:
        yield client


def assert_error(response, status, code):
    assert response.status_code == status
    error = response.json()["error"]
    assert error["code"] == code
    assert error["message"]
    assert UUID(error["request_id"]).version == 4
    assert response.headers["x-request-id"] == error["request_id"]
    return error


def test_valid(client):
    assert (
        client.post("/test/input", json={"count": 2, "label": "abc"}).status_code == 200
    )


@pytest.mark.parametrize(
    "body",
    [
        {"label": "ok"},
        {"count": "fake-otp-654321", "label": "ok"},
        {"count": 20, "label": "ok"},
        {"count": 2, "label": "x" * 1000},
        {"count": "<script>synthetic</script>", "label": "ok"},
        {"count": "' OR 'synthetic'='synthetic", "label": "ok"},
    ],
)
def test_invalid_schema(client, body, caplog):
    response = client.post("/test/input", json=body)
    error = assert_error(response, 422, "VALIDATION_ERROR")
    assert error["details"]
    assert all(detail["location"] == "body" for detail in error["details"])
    for value in body.values():
        if isinstance(value, str) and value != "ok":
            assert value not in response.text + caplog.text


@pytest.mark.parametrize(
    "payload", [b'{"fake-password-123":', b"{} trailing-secret", b'{"label":"\xff"}']
)
def test_malformed(client, payload, caplog):
    response = client.post(
        "/test/input", content=payload, headers={"Content-Type": "application/json"}
    )
    assert_error(response, 400, "MALFORMED_JSON")
    assert "fake-password-123" not in response.text + caplog.text
    assert "trailing-secret" not in response.text + caplog.text


@pytest.mark.parametrize(
    "status,code", [(400, "BAD_REQUEST"), (409, "CONFLICT"), (429, "HTTP_ERROR")]
)
def test_http_exception(client, status, code, caplog):
    response = client.get(f"/test/expected/{status}")
    assert_error(response, status, code)
    assert "x-private" not in response.headers
    assert PRIVATE not in response.text + caplog.text


def test_framework_errors(client):
    assert_error(client.get("/unknown"), 404, "NOT_FOUND")
    response = client.post("/api/v1/health/live")
    assert_error(response, 405, "METHOD_NOT_ALLOWED")
    assert "GET" in response.headers["allow"]


def test_unexpected_and_redaction(client, caplog):
    response = client.get(
        "/test/unexpected?dob=2000-01-02",
        headers={
            "Authorization": "Bearer fake-api-token-abc",
            "Cookie": "test=fake-otp-654321",
        },
    )
    error = assert_error(response, 500, "INTERNAL_SERVER_ERROR")
    records = [json.loads(r.message) for r in caplog.records if r.name == "astro.api"]
    assert len(records) == 1
    record = records[0]
    assert record["request_id"] == error["request_id"]
    assert record["route"] == "/test/unexpected"
    assert (
        record["event"] == "unhandled_exception"
        and record["severity"] == "ERROR"
        and record["timestamp"]
    )
    for secret in (
        PRIVATE,
        "/internal/private.py",
        "Traceback",
        "fake-api-token-abc",
        "fake-otp-654321",
        "2000-01-02",
    ):
        assert secret not in response.text + caplog.text
    assert client.get("/api/v1/health/live").status_code == 200


@pytest.mark.parametrize(
    "incoming", [None, str(uuid4()), "invalid", "x" * 4096, "bad\r\nX-Fake: value"]
)
def test_ids(client, incoming):
    response = client.get(
        "/unknown", headers={} if incoming is None else {"X-Request-ID": incoming}
    )
    error = assert_error(response, 404, "NOT_FOUND")
    assert error["request_id"] != incoming
    assert "x-fake" not in response.headers


def test_context_isolation(app):
    async def run():
        async with httpx2.AsyncClient(
            transport=httpx2.ASGITransport(app=app), base_url="http://test"
        ) as client:

            async def probe():
                response = await client.get("/test/context")
                rid = response.headers["x-request-id"]
                assert response.json() == [rid, rid]
                assert request_context.get() is None
                return rid

            assert len(set(await asyncio.gather(*(probe() for _ in range(12))))) == 12

    asyncio.run(run())


def test_health_headers_and_log_context(client, caplog):
    live = client.get("/api/v1/health/live")
    ready = client.get("/api/v1/health/ready")
    assert live.status_code == 200 and ready.status_code == 503
    assert UUID(live.headers["x-request-id"]).version == 4
    assert ready.json()["checks"] == {"postgresql": "up", "redis": "down"}
    record = json.loads(
        next(r.message for r in caplog.records if r.name == "astro.api")
    )
    assert record["request_id"] == ready.headers["x-request-id"]
    assert record["route"] == "/api/v1/health/ready"


def test_isolated_uvicorn_http(app, caplog):
    # Bind an ephemeral loopback socket; only the test app contains these routes.
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(app, access_log=False, log_config=None))
        thread = threading.Thread(
            target=server.run, kwargs={"sockets": [listener]}, daemon=True
        )
        thread.start()
        try:
            deadline = time.monotonic() + 5
            while (
                not server.started and thread.is_alive() and time.monotonic() < deadline
            ):
                time.sleep(0.01)
            assert server.started
            with httpx2.Client(
                base_url=f"http://127.0.0.1:{port}", trust_env=False, timeout=3
            ) as client:
                invalid = client.post(
                    "/test/input",
                    content=b'{"',
                    headers={"Content-Type": "application/json"},
                )
                assert_error(invalid, 400, "MALFORMED_JSON")
                assert_error(
                    client.post("/test/input", json={}), 422, "VALIDATION_ERROR"
                )
                response = client.get("/test/unexpected")
                assert_error(response, 500, "INTERNAL_SERVER_ERROR")
                assert PRIVATE not in response.text + caplog.text
                assert "Traceback" not in response.text
                assert client.get("/api/v1/health/live").status_code == 200
        finally:
            server.should_exit = True
            thread.join(timeout=5)
        assert not thread.is_alive()
