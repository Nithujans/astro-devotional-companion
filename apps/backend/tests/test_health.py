import asyncio
from time import monotonic
from unittest.mock import AsyncMock

import asyncpg
import pytest
from fastapi.testclient import TestClient
from redis.exceptions import ConnectionError as RedisConnectionError

from app.config import Settings
from app.main import create_app


@pytest.fixture
def settings(monkeypatch):
    monkeypatch.setenv("POSTGRES_DB", "synthetic")
    monkeypatch.setenv("POSTGRES_USER", "synthetic")
    monkeypatch.setenv("POSTGRES_PASSWORD", "synthetic-private-value")
    return Settings(health_timeout_seconds=0.1)


@pytest.mark.parametrize("pg,redis", [(True, True), (False, True), (True, False)])
def test_liveness_is_independent(settings, pg, redis):
    probes = [AsyncMock(return_value=value) for value in (pg, redis)]
    with TestClient(create_app(settings, *probes)) as client:
        response = client.get("/api/v1/health/live")
    assert response.status_code == 200
    assert response.json() == {"status": "alive"}
    for probe in probes:
        probe.assert_not_awaited()


@pytest.mark.parametrize(
    "pg,redis", [(True, True), (False, True), (True, False), (False, False)]
)
def test_readiness(settings, pg, redis, caplog):
    sensitive = "postgresql://synthetic:synthetic-private-value@internal.invalid"
    pg_probe = AsyncMock(
        return_value=True,
        side_effect=None if pg else asyncpg.InvalidPasswordError(sensitive),
    )
    redis_probe = AsyncMock(
        return_value=True,
        side_effect=None if redis else RedisConnectionError(sensitive),
    )
    with TestClient(create_app(settings, pg_probe, redis_probe)) as client:
        response = client.get("/api/v1/health/ready")
    healthy = pg and redis
    assert response.status_code == (200 if healthy else 503)
    assert response.json() == {
        "status": "ready" if healthy else "not_ready",
        "checks": {
            "postgresql": "up" if pg else "down",
            "redis": "up" if redis else "down",
        },
    }
    for token in ("postgresql://", "internal.invalid", "synthetic-private-value"):
        assert token not in response.text + caplog.text


def test_timeout(settings):
    async def slow(_settings):
        await asyncio.sleep(10)
        return True

    with TestClient(create_app(settings, slow, AsyncMock(return_value=True))) as client:
        start = monotonic()
        response = client.get("/api/v1/health/ready")
        elapsed = monotonic() - start
    assert elapsed < settings.health_timeout_seconds + 0.25
    assert response.status_code == 503
    assert response.json()["checks"] == {"postgresql": "down", "redis": "up"}


def test_recovers_without_restart(settings):
    postgres = AsyncMock(side_effect=[ConnectionRefusedError(), True])
    with TestClient(
        create_app(settings, postgres, AsyncMock(return_value=True))
    ) as client:
        assert client.get("/api/v1/health/ready").status_code == 503
        assert client.get("/api/v1/health/ready").status_code == 200
