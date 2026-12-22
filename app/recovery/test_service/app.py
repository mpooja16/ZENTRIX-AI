"""Isolated test application for ZENTRIX recovery demonstrations."""

from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="ZENTRIX Recovery Test Service")

STARTED_AT = datetime.now(timezone.utc)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "zentrix-test-service",
        "started_at": STARTED_AT.isoformat(),
    }


@app.get("/")
def root():
    return {"message": "ZENTRIX test service is running"}