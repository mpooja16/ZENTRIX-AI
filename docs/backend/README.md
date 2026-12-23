# ZENTRIX AI — Backend Documentation

## Backend overview

ZENTRIX uses Python and FastAPI to provide system monitoring, anomaly analysis, trend analysis, incident management, multi-agent analysis, calibration and controlled recovery.

## Backend technologies

- Python
- FastAPI
- SQLite
- Pydantic
- psutil-based system monitoring
- Statistical anomaly detection
- Short-horizon trend extrapolation
- Sequential Python agent orchestration

## Documentation

1. [API Reference](01-api-reference.md)
2. [Database Schema](02-database-schema.md)
3. [Backend Module Architecture](03-backend-modules.md)

## Application entry point

`app/api/main.py`

## Database implementation

`app/storage/database.py`

## Important implementation boundaries

- Detection uses statistical methods and baselines.
- Prediction uses short-term trend extrapolation.
- Root cause analysis provides probable diagnoses.
- Five specialised Python agents execute sequentially.
- Healthy telemetry requires operator confirmation.
- Test-service recovery requires explicit operator approval.
- Incident metric verification is observational and does not itself execute recovery.
