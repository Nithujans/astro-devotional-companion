import json
import logging
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel
from starlette.datastructures import MutableHeaders
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse, Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.request_context import log_event, request_context


class ErrorBody(BaseModel):
    code: str
    message: str
    request_id: str
    details: list[dict[str, str]] | None = None


MESSAGES = {
    400: ("BAD_REQUEST", "The request could not be processed."),
    404: ("NOT_FOUND", "The requested resource was not found."),
    405: ("METHOD_NOT_ALLOWED", "This method is not allowed."),
    409: ("CONFLICT", "The request conflicts with the current state."),
    422: ("VALIDATION_ERROR", "The request contains invalid data."),
    500: ("INTERNAL_SERVER_ERROR", "An internal server error occurred."),
}
MALFORMED = ("MALFORMED_JSON", "The request body contains invalid JSON.")
METHODS = {"GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "TRACE", "CONNECT"}


def error_response(
    status: int,
    *,
    description: tuple[str, str] | None = None,
    details: list[dict[str, str]] | None = None,
    headers: dict[str, str] | None = None,
    event: str = "api_error",
) -> JSONResponse:
    code, message = description or MESSAGES.get(status, ("HTTP_ERROR", "The request could not be processed."))
    request_id, _ = request_context.get()  # Set by RequestMiddleware for HTTP requests.
    error = ErrorBody(code=code, message=message, request_id=request_id, details=details)
    log_event(logging.ERROR if status >= 500 else logging.WARNING, event, code=code, status=status)
    return JSONResponse({"error": error.model_dump(exclude_none=True)}, status_code=status, headers=headers)


class RequestMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        request_id = str(uuid4())
        token = request_context.set((request_id, scope))
        started = False

        async def correlated_send(message: Message) -> None:
            nonlocal started
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["X-Request-ID"] = request_id
                started = True
            await send(message)

        try:
            await self.app(scope, receive, correlated_send)
        except Exception:
            if started:
                # Let the server terminate an incomplete stream without logging its original exception.
                log_event(logging.ERROR, "response_already_started")
                raise RuntimeError("Response terminated after headers were sent") from None
            await error_response(500, event="unhandled_exception")(scope, receive, correlated_send)
        finally:
            request_context.reset(token)


async def validation_error(request: Request, exc: RequestValidationError) -> Response:
    if isinstance(exc.__cause__, json.JSONDecodeError):
        return error_response(400, description=MALFORMED)
    # Locations may contain submitted dictionary keys. Only expose the input source
    # and top-level names explicitly declared by the route's body model.
    body_field = getattr(request.scope.get("route"), "body_field", None)
    declared = getattr(getattr(body_field, "type_", None), "model_fields", {})
    details = []
    for issue in exc.errors()[:16]:
        loc = issue.get("loc") or ()
        source = loc[0] if loc and loc[0] in ("body", "query", "path", "header", "cookie") else "request"
        detail = {"location": source}
        if source == "body" and len(loc) > 1 and loc[1] in declared:
            detail["field"] = loc[1]
        if detail not in details:
            details.append(detail)
    return error_response(422, details=details)


async def http_error(request: Request, exc: HTTPException) -> Response:
    if exc.status_code == 400 and isinstance(exc.__cause__, UnicodeDecodeError):
        return error_response(400, description=MALFORMED)
    headers = {}
    if exc.status_code == 405 and exc.headers:
        allow = next((v for k, v in exc.headers.items() if k.lower() == "allow"), "")
        methods = [m.strip() for m in allow.split(",")]
        if methods and all(method in METHODS for method in methods):
            headers["Allow"] = ", ".join(methods)
    if exc.status_code in (204, 205, 304) or exc.status_code < 200:
        return Response(status_code=exc.status_code)
    return error_response(exc.status_code, headers=headers)


def install_error_handling(app: FastAPI) -> None:
    app.add_exception_handler(RequestValidationError, validation_error)
    app.add_exception_handler(HTTPException, http_error)
    app.add_middleware(RequestMiddleware)
