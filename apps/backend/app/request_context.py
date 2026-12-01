import json
import logging
from contextvars import ContextVar
from datetime import UTC, datetime

from starlette.types import Scope

# ASGI scope is request-local; route matching fills in the template downstream.
request_context: ContextVar[tuple[str, Scope] | None] = ContextVar(
    "astro_request", default=None
)
logger = logging.getLogger("astro.api")


def log_event(level: int, event: str, **safe_fields: str | int) -> None:
    context = request_context.get()
    route = getattr(context[1].get("route"), "path", None) if context else None
    record = {
        "timestamp": datetime.now(UTC).isoformat(),
        "severity": logging.getLevelName(level),
        "event": event,
        "request_id": context[0] if context else None,
        "route": route,
        **safe_fields,
    }
    logger.log(level, json.dumps(record))
