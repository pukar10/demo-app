import os

from fastapi import FastAPI

app = FastAPI(title="demo-app")


@app.get("/")
def root() -> dict[str, str]:
    return {"name": "demo-app"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/version")
def version() -> dict[str, str]:
    return {
        "version": os.getenv("APP_VERSION", "dev"),
        "commit_sha": os.getenv("COMMIT_SHA", "unknown"),
        "environment": os.getenv("DEPLOYMENT_ENVIRONMENT", "local"),
    }
