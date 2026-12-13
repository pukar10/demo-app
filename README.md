# demo-app

A lightweight FastAPI service for testing multi-cluster GitOps.

## Run locally

Install [uv](https://docs.astral.sh/uv/), then run:

```sh
uv sync --locked
uv run uvicorn app:app --host 0.0.0.0 --port 8000
```

The service provides:

| Endpoint | Response |
| --- | --- |
| `GET /` | `{"name":"demo-app"}` |
| `GET /health` | `{"status":"ok"}` |
| `GET /version` | Version, commit SHA, and deployment environment |

`/version` reads these environment variables at runtime:

| Variable | Default |
| --- | --- |
| `APP_VERSION` | `dev` |
| `COMMIT_SHA` | `unknown` |
| `DEPLOYMENT_ENVIRONMENT` | `local` |

## Development

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
```

## Container

```sh
docker build --build-arg APP_VERSION=1.2.3 --build-arg COMMIT_SHA="$(git rev-parse HEAD)" -t demo-app .
docker run --rm -p 8000:8000 -e DEPLOYMENT_ENVIRONMENT=staging demo-app
```

The image runs as non-root on port 8000. Build-time version and SHA values can
also be overridden with environment variables at runtime.

## CI and releases

Pull requests run lint, formatting, tests, and a container build without
publishing. Successful pushes to `main` publish
`ghcr.io/pslabs3/demo-app:sha-<full-commit-sha>`. Push a tag such as `v1.2.3`
or `v1.2.3-rc.1` to build and publish the corresponding semantic version image,
such as `ghcr.io/pslabs3/demo-app:1.2.3`. Release tags do not overwrite the
main-branch SHA image, and no `latest` tag is published. Tags containing SemVer
build metadata (`+...`) are not supported as Docker tags.

The workflow's `GITHUB_TOKEN` must have permission to publish the
`pslabs3/demo-app` GHCR package; grant this repository package access in GHCR
when the package belongs to another account or organization.

This repository does not deploy to Kubernetes or modify infrastructure.
Argo CD and Kargo handle deployment and promotion via `pslabs3/infra`.
demo-app
