# API v1 error handling

This is the S0-03 implementation convention for plan §3.3 and M26/M30/M31. The v1 HTTP error body contains an `error` object with three required strings: a stable `code`, a public `message`, and a `request_id`. Validation errors may also include `details`, an array of objects with `location` and an optional declared `field`.

```json
{"error":{"code":"VALIDATION_ERROR","message":"The request contains invalid data.","request_id":"6a8ec53a-a638-4cd9-aa0c-96da0d89d951","details":[{"location":"body","field":"count"}]}}
```

| Status | Code | Condition |
|---|---|---|
| 400 | MALFORMED_JSON | Invalid JSON syntax or a body decoding failure. |
| 400 | BAD_REQUEST | Other explicit bad request. |
| 404 | NOT_FOUND | Missing resource or unknown route. |
| 405 | METHOD_NOT_ALLOWED | Unsupported method. A validated Allow list is preserved. |
| 409 | CONFLICT | Explicit conflict. |
| 422 | VALIDATION_ERROR | Valid JSON fails schema validation, or another request parameter fails validation. |
| 500 | INTERNAL_SERVER_ERROR | Unexpected application failure before response headers have been sent. |
| Other error status | HTTP_ERROR | Preserve the status and use a generic message. |

Every application HTTP response carries a fresh server-generated UUIDv4 in X-Request-ID. Error bodies carry the same ID. Incoming correlation IDs are ignored, including valid UUIDs. The ASGI middleware establishes request-local context, propagates it across awaited work and resets it on exit. Health response bodies, including dependency-related 503 responses, retain the Increment 1 contract.

Validation details use only a fixed input-source vocabulary and matching top-level body model field names. Inspect at most 16 reported locations; omit submitted dictionary keys, values, validation messages and context. HTTP exception detail and arbitrary exception headers are private. Error responses use predefined messages.

JSON diagnostic records include UTC timestamp, severity, event, request ID and the matched route template when available. Dependency failures add a fixed dependency label. Unexpected exceptions log a classification and status without exception text or traceback. Raw URLs, query values, bodies, credentials and cookies are excluded. Uvicorn access logging is disabled in Compose. If streaming has already started, the status cannot be replaced; the middleware logs a safe event and signals stream termination.

See [Sprint 0 test results](../sprints/sprint-00/TEST_RESULTS.md) for unit, isolated Uvicorn and live Compose verification.

## Browser access and response headers

CORS_ALLOWED_ORIGINS is a JSON array of exact canonical HTTP(S) origins. The default is []. To allow the local frontend, set CORS_ALLOWED_ORIGINS='["http://localhost:3000"]' in the local .env, then recreate the backend with Compose. Use the browser's serialized origin (lowercase host, no default port, trailing slash, path, credentials, query, fragment or wildcard).

Only GET is advertised for preflight. Only CORS-safelisted request headers are accepted; Authorization and custom headers are denied. Cross-origin credential permission is always disabled. Allowed origins can read X-Request-ID. An unlisted origin can receive an HTTP response without browser permission to read it. Routes still enforce their own methods. Denied preflights use the sanitized 400 envelope.

The outer response policy creates the correlation context and sets X-Request-ID, X-Content-Type-Options: nosniff, Referrer-Policy: no-referrer, X-Frame-Options: DENY and Content-Security-Policy. CORS runs inside it, around the unexpected-error handler and router. This gives handled errors, 500 fallback responses, readiness failures and intercepted OPTIONS requests the same response headers.

The API CSP is "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'". Only the built-in development documentation HTML uses the separate asset policy in app/security.py for inline bootstrap, Swagger/ReDoc CDN assets, fonts, icons and same-origin OpenAPI access. HSTS is deferred to a confirmed HTTPS deployment (FR-26.1). The local HTTP service emits no HSTS, including when a client supplies X-Forwarded-Proto.
