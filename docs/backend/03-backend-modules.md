# 03 — ZENTRIX AI Backend Module Architecture

## Overview

The backend is divided into specialised Python packages. Each package handles a distinct responsibility in the reliability monitoring and recovery workflow.

## Module structure

```text
app/
├── api/
├── monitoring/
├── log_monitoring/
├── detection/
├── prediction/
├── diagnosis/
├── services/
├── ai_agents/
├── orchestration/
├── recovery/
├── storage/
└── config.py
```

## Module responsibilities

| Module | Responsibility |
|---|---|
| `api/` | FastAPI application and HTTP endpoints |
| `monitoring/` | Host telemetry collection |
| `log_monitoring/` | Application log analysis |
| `detection/` | Statistical anomaly detection |
| `prediction/` | Trend analysis and short-term extrapolation |
| `diagnosis/` | Probable root cause analysis |
| `services/` | Application-level analysis coordination |
| `ai_agents/` | Five specialised Python agent components |
| `orchestration/` | Sequential multi-agent coordination |
| `recovery/` | Recovery planning, execution and test-service support |
| `storage/` | SQLite persistence and database operations |
| `config.py` | Application configuration, including database path |

## Main execution flow

```mermaid
flowchart TD
    API["FastAPI API"]
    SERVICE["Analysis Service"]
    MON["Monitoring Collector"]
    LOG["Log Monitoring"]
    DET["Anomaly Detection"]
    PRED["Trend Prediction"]
    DIAG["Root Cause Diagnosis"]
    DB[("SQLite Storage")]
    ORCH["Multi-Agent Orchestrator"]
    AGENTS["Five Specialised Agents"]
    PLAN["Recovery Planner"]
    EXEC["Recovery Executor"]
    TEST["Isolated Test Service"]

    API --> SERVICE
    SERVICE --> MON
    SERVICE --> LOG
    MON --> DET
    MON --> PRED
    DET --> DIAG
    PRED --> DIAG
    LOG --> DIAG
    SERVICE --> DB
    DIAG --> DB

    API --> ORCH
    ORCH --> AGENTS
    AGENTS --> API

    DIAG --> PLAN
    PLAN --> EXEC
    EXEC --> TEST
```

## Important implementation files

| File | Purpose |
|---|---|
| `app/api/main.py` | FastAPI routes and application setup |
| `app/storage/database.py` | SQLite schema and persistence functions |
| `app/ai_agents/agents.py` | Specialised agent implementations |
| `app/orchestration/zentrix_orchestrator.py` | Agent execution coordination |
| `app/prediction/trend.py` | Trend analysis |
| `app/recovery/executor.py` | Approved test-service recovery execution |

## Architecture characteristics

- Modular Python backend.
- REST-based communication through FastAPI.
- SQLite persistence.
- Sequential agent orchestration.
- Statistical anomaly detection.
- Short-horizon trend estimation.
- Operator-controlled test-service recovery.

The module diagram represents logical responsibilities and interactions. It does not imply that every package runs as a separate process or independent service.
