FROM ghcr.io/astral-sh/uv:0.13.15 AS uv

FROM python:3.12-slim AS builder
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

FROM python:3.12-slim AS runtime
WORKDIR /app
ARG APP_VERSION=dev
ARG COMMIT_SHA=unknown
ENV APP_VERSION=${APP_VERSION} \
    COMMIT_SHA=${COMMIT_SHA} \
    DEPLOYMENT_ENVIRONMENT=local \
    PATH="/app/.venv/bin:${PATH}" \
    PYTHONUNBUFFERED=1
COPY --from=builder /app/.venv /app/.venv
COPY app.py ./
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
