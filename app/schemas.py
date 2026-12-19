"""Shared response schemas."""
from typing import Any
from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str
    service: str

class AnalysisResponse(BaseModel):
    incident_id: int
    timestamp: str
    metrics: dict[str, Any]
    detection: dict[str, Any]
    diagnosis: dict[str, Any]
    recovery: dict[str, Any]
