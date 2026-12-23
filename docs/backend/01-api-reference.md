# 01 — ZENTRIX AI REST API Reference

## Overview

The FastAPI backend exposes HTTP endpoints for monitoring, analysis, incident management, calibration and controlled recovery.

**Application title:** ZENTRIX AI  
**API version:** 0.3.0  
**Local backend:** http://127.0.0.1:8001

## 1. System endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Returns project name, status and API version |
| GET | `/health` | Returns backend health status |

## 2. Monitoring endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/metrics/current` | Collects current host metrics |
| GET | `/trends/current` | Analyses the latest ten telemetry samples |

## 3. Incident and analysis endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/incidents/analyze` | Runs the current system analysis pipeline |
| GET | `/incidents` | Lists recent incidents; limit defaults to 25 and is restricted to 1–100 |
| GET | `/incidents/{incident_id}` | Retrieves a specific incident; returns 404 if not found |

## 4. Multi-agent endpoint

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/ai-agents/analyze` | Runs the existing analysis pipeline and coordinates five specialised agents |

The multi-agent endpoint supplies current metrics, detection results, recent telemetry history and application log analysis to the orchestrator. Its combined result is added to the analysis response.

## 5. Calibration endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/calibration/status` | Returns approved sample count and calibration status |
| POST | `/calibration/collect` | Collects eligible telemetry as a pending candidate |
| GET | `/calibration/candidates` | Lists candidates filtered by status |
| POST | `/calibration/candidates/{candidate_id}/decision` | Approves or rejects a pending candidate |
| POST | `/calibration/approve` | Saves a currently healthy sample after operator confirmation |
| POST | `/calibration/run` | Calibrates the detector using approved healthy samples |

### Calibration rules

- At least five approved healthy samples are required to run calibration.
- Candidate status can be `pending`, `approved` or `rejected`.
- Explicit operator confirmation is required for candidate decisions and direct healthy-sample approval.
- CPU, memory and disk values must be within the accepted 0–100 range when stored as healthy samples or calibration candidates.

## 6. Recovery endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/recovery/verify/{incident_id}` | Compares current CPU, memory and disk metrics with an incident snapshot |
| POST | `/recovery/execute-test-service` | Executes the isolated test-service restart after operator approval |

### Recovery request example

```json
{
  "operator_confirmed": true
}
```

The restart endpoint requires explicit operator confirmation.

### Important distinction

`/recovery/verify/{incident_id}` performs observational metric comparison. It does not restart a service or prove that a recovery action occurred.

`/recovery/execute-test-service` invokes the recovery executor for the dedicated ZENTRIX test service.

## 7. Common HTTP error behaviour

| Status | Meaning |
|---|---|
| 400 | Invalid input, missing approval or insufficient calibration samples |
| 404 | Incident or pending calibration candidate not found; test-service target not found |
| 200 | Successful endpoint response |

Other framework or runtime errors may also occur depending on the request and execution environment.

## API architecture

```mermaid
flowchart TB
    UI["React Dashboard"]
    PROXY["Vite Development Proxy"]
    API["FastAPI Application"]
    MON["Monitoring"]
    ANALYSIS["Analysis and Detection"]
    AGENT["Multi-Agent Orchestrator"]
    CAL["Calibration"]
    REC["Recovery"]
    DB[("SQLite Database")]

    UI --> PROXY --> API
    API --> MON
    API --> ANALYSIS
    API --> AGENT
    API --> CAL
    API --> REC
    MON --> DB
    ANALYSIS --> DB
    CAL --> DB
    REC --> DB
```
