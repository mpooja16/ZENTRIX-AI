# 04 — Multi-Agent Architecture

## Overview

ZENTRIX uses five specialised Python agent components coordinated by a central orchestrator. They execute sequentially and share information through a context dictionary.

## Architecture diagram

```mermaid
flowchart TB
    USER["System Operator"]
    API["FastAPI: POST /ai-agents/analyze"]
    INPUT["Existing Analysis Pipeline<br/>Metrics, Detection, Logs and Telemetry History"]
    ORCH["ZENTRIX Multi-Agent Orchestrator"]

    subgraph AGENTS["Sequential Agent Execution"]
        A1["1. Monitoring Agent"]
        A2["2. Anomaly Detection Agent"]
        A3["3. Prediction Agent"]
        A4["4. Root Cause Analysis Agent"]
        A5["5. Recovery Planning Agent"]
        A1 --> A2 --> A3 --> A4 --> A5
    end

    CTX[("Shared Context Dictionary")]
    RESULT["Combined Multi-Agent Analysis Result"]

    USER -->|"Request analysis"| API
    API --> INPUT
    INPUT --> ORCH
    ORCH --> A1
    A1 -.->|"Writes findings"| CTX
    A2 -.->|"Writes findings"| CTX
    A3 -.->|"Writes findings"| CTX
    A4 -.->|"Writes findings"| CTX
    A5 -.->|"Writes findings"| CTX
    CTX -.->|"Shared information"| A2
    CTX -.-> A3
    CTX -.-> A4
    CTX -.-> A5
    A5 --> RESULT
    RESULT --> API
    API -->|"JSON response"| USER
```

## Agent responsibilities

| Agent | Input | Responsibility | Output |
|---|---|---|---|
| Monitoring Agent | Current metrics | Summarises system health | Monitoring summary |
| Anomaly Detection Agent | Detection results | Summarises abnormal behaviour | Anomaly findings |
| Prediction Agent | Recent telemetry | Analyses short-term trends | Forecast information |
| Root Cause Analysis Agent | Metrics, logs and evidence | Identifies probable causes | Diagnosis summary |
| Recovery Planning Agent | Analysis and diagnosis results | Recommends a recovery action | Recovery recommendation |

## Execution process

1. The operator requests multi-agent analysis through the dashboard.
2. FastAPI invokes the existing analysis pipeline and retrieves recent telemetry.
3. The orchestrator passes the analysis context to the first agent.
4. Each agent processes the available context in sequence.
5. Agent outputs are shared through the context dictionary.
6. The combined result is returned through the API to the dashboard.

## Implementation boundary

These are specialised Python components, not independent LLM-powered agents. The current implementation uses sequential orchestration and a shared in-memory context dictionary. The prediction component performs short-horizon linear extrapolation, not trained ML failure prediction.
