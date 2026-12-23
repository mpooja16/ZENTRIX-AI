# 01 — Overall System Architecture

## Overview

ZENTRIX follows a layered architecture. The React dashboard communicates with a FastAPI backend, which coordinates monitoring, reliability analysis, multi-agent processing, persistence and controlled recovery.

## Architecture diagram

```mermaid
flowchart TB
    subgraph UI["1. Presentation Layer"]
        DASH["React + TypeScript Dashboard"]
        PAGES["Overview | Incidents | Analytics | AI Agents | Recovery"]
        DASH --> PAGES
    end

    subgraph API["2. API and Application Layer"]
        FAST["FastAPI Backend"]
        ENDPOINTS["Health | Metrics | Trends | Incidents | Agent Analysis | Recovery"]
        FAST --> ENDPOINTS
    end

    subgraph MON["3. Monitoring Layer"]
        COL["System Telemetry Collector"]
        RES["CPU | Memory | Disk | Network I/O"]
        LOG["Application Log Reader"]
        COL --> RES
    end

    subgraph ANALYSIS["4. Reliability Analysis Layer"]
        DET["Statistical Anomaly Detection"]
        TREND["Trend Analysis and Short-Term Forecasting"]
        RCA["Heuristic Probable Root Cause Analysis"]
        HIST["Historical Evidence Analysis"]
        PLAN["DRY_RUN Recovery Planner"]
    end

    subgraph AGENT["5. Multi-Agent Orchestration Layer"]
        ORCH["Sequential Python Orchestrator"]
        A1["Monitoring Agent"]
        A2["Anomaly Detection Agent"]
        A3["Prediction Agent"]
        A4["Root Cause Analysis Agent"]
        A5["Recovery Planning Agent"]
        CTX[("Shared Context Dictionary")]
        ORCH --> A1 --> A2 --> A3 --> A4 --> A5
        A1 -.-> CTX
        A2 -.-> CTX
        A3 -.-> CTX
        A4 -.-> CTX
        A5 -.-> CTX
    end

    subgraph DATA["6. Persistence Layer"]
        DB[("SQLite Database")]
        T["Telemetry Samples"]
        I["Incident Records"]
        B["Baselines and Calibration Data"]
        DB --- T
        DB --- I
        DB --- B
    end

    subgraph REC["7. Controlled Recovery Layer"]
        APPROVAL["Operator Approval"]
        EXEC["Recovery Executor"]
        TEST["Isolated ZENTRIX Test Service"]
        VERIFY["Post-Recovery Health Verification"]
        APPROVAL --> EXEC --> TEST --> VERIFY
    end

    UI <-->|HTTP / JSON through Vite proxy| API
    API --> MON
    MON --> DET
    MON --> TREND
    LOG --> RCA
    DET --> RCA
    TREND --> RCA
    HIST --> RCA
    MON --> DB
    DET --> DB
    TREND --> DB
    RCA --> DB
    API --> ORCH
    RCA --> PLAN
    ORCH --> PLAN
    PLAN --> APPROVAL
    API --> REC
    REC --> DB
```

## Layer responsibilities

1. Presentation: displays system status, metrics, incidents, agent results and recovery actions.
2. API: exposes backend functionality through HTTP endpoints.
3. Monitoring: collects host telemetry and reads application logs.
4. Reliability analysis: detects anomalies, analyses trends and generates probable diagnoses.
5. Multi-agent orchestration: executes five specialised Python components sequentially.
6. Persistence: stores telemetry, incidents, baselines and calibration information in SQLite.
7. Controlled recovery: requires approval, executes the isolated test-service restart and verifies health.

## Main data flow

Host telemetry and logs are collected by the monitoring layer. Analysis modules produce detection, trend and diagnosis results. The orchestrator coordinates the specialised agents. Results are returned to the dashboard and relevant records are persisted. Recovery is performed only after operator approval.
