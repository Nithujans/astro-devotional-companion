FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim@sha256:e5b65587bce7de595f299855d7385fe7fca39b8a74baa261ba1b7147afa78e58 AS base
WORKDIR /backend
ENV PATH="/backend/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY app ./app
COPY alembic.ini .
COPY migrations ./migrations

FROM base AS tests
RUN uv sync --locked --no-install-project
COPY tests ./tests
USER 65534:65534
CMD ["python", "-m", "pytest", "-p", "no:cacheprovider", "-q"]

FROM base AS development
USER 65534:65534
CMD ["uvicorn", "app.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
