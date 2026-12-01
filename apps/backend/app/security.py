from uuid import uuid4

from starlette.datastructures import Headers, MutableHeaders
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.errors import error_response
from app.request_context import request_context

API_CSP = (
    "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
)
# FastAPI's built-in development HTML loads Swagger UI/ReDoc from jsDelivr.
DOCS_CSP = (
    API_CSP + "; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
    "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; "
    "font-src https://fonts.gstatic.com; img-src 'self' data: https://fastapi.tiangolo.com; "
    "connect-src 'self'; worker-src blob:"
)


class ApiCorsMiddleware(CORSMiddleware):
    def preflight_response(self, request_headers: Headers) -> Response:
        response = super().preflight_response(request_headers)
        if response.status_code == 400:
            # Retain CORS/Vary semantics while using the shared safe error body.
            headers = {
                key: value
                for key, value in response.headers.items()
                if key.startswith("access-control-") or key == "vary"
            }
            return error_response(400, headers=headers)
        return response


class ResponsePolicyMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request_id = str(uuid4())
        token = request_context.set((request_id, scope))

        async def send_headers(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers["X-Request-ID"] = request_id
                headers["X-Content-Type-Options"] = "nosniff"
                headers["Referrer-Policy"] = "no-referrer"
                headers["X-Frame-Options"] = "DENY"
                docs_html = scope["path"] in {
                    "/docs",
                    "/redoc",
                    "/docs/oauth2-redirect",
                } and headers.get("content-type", "").startswith("text/html")
                headers["Content-Security-Policy"] = DOCS_CSP if docs_html else API_CSP
            await send(message)

        try:
            await self.app(scope, receive, send_headers)
        finally:
            request_context.reset(token)
