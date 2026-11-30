import asyncio
import json
import logging
from collections.abc import Awaitable, Callable

import asyncpg
from redis.asyncio import Redis
from redis.exceptions import RedisError

from app.config import Settings

Probe = Callable[[Settings], Awaitable[bool]]
logger = logging.getLogger("astro.health")


async def postgres_ready(settings: Settings) -> bool:
    connection = await asyncpg.connect(
        host=settings.postgres_host,
        port=settings.postgres_port,
        database=settings.postgres_db,
        user=settings.postgres_user,
        password=settings.postgres_password.get_secret_value(),
        timeout=settings.health_timeout_seconds,
        command_timeout=settings.health_timeout_seconds,
    )
    try:
        return await connection.fetchval("SELECT 1") == 1
    finally:
        connection.terminate()


async def redis_ready(settings: Settings) -> bool:
    async with Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        socket_connect_timeout=settings.health_timeout_seconds,
        socket_timeout=settings.health_timeout_seconds,
    ) as client:
        return await client.ping()


async def check(name: str, probe: Probe, settings: Settings) -> str:
    try:
        async with asyncio.timeout(settings.health_timeout_seconds):
            if await probe(settings):
                return "up"
    except (OSError, asyncpg.PostgresError, asyncpg.InterfaceError, RedisError):
        pass

    logger.warning(json.dumps({"event": "dependency_unavailable", "dependency": name}))
    return "down"
