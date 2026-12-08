import asyncio

from fastapi import APIRouter, FastAPI
from fastapi.responses import JSONResponse

from app.config import Settings
from app.errors import install_error_handling
from app.modules.dasha.api import router as dasha_router
from app.probes import Probe, check, postgres_ready, redis_ready
from app.security import ApiCorsMiddleware, ResponsePolicyMiddleware


def create_app(
    settings: Settings | None = None,
    postgres: Probe = postgres_ready,
    redis: Probe = redis_ready,
) -> FastAPI:
    config = settings or Settings()
    app = FastAPI(title="ASTRO development API", version="0.1.0")
    install_error_handling(app)
    app.add_middleware(
        ApiCorsMiddleware,
        allow_origins=config.cors_allowed_origins,
        allow_methods=["GET"],
        allow_headers=[],
        allow_credentials=False,
        expose_headers=["X-Request-ID"],
    )
    app.add_middleware(ResponsePolicyMiddleware)
    router = APIRouter(prefix="/api/v1/health", tags=["health"])

    @router.get("/live")
    async def live() -> dict[str, str]:
        return {"status": "alive"}

    @router.get("/ready", responses={503: {"description": "Dependency unavailable"}})
    async def ready() -> JSONResponse:
        pg_status, redis_status = await asyncio.gather(
            check("postgresql", postgres, config), check("redis", redis, config)
        )
        healthy = pg_status == redis_status == "up"
        return JSONResponse(
            {
                "status": "ready" if healthy else "not_ready",
                "checks": {"postgresql": pg_status, "redis": redis_status},
            },
            status_code=200 if healthy else 503,
            headers={"Cache-Control": "no-store"},
        )

    app.include_router(dasha_router)
    app.include_router(router)
    return app
