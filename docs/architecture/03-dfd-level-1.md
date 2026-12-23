# 03 — Data Flow Diagram: Level 1

## Overview

The Level 1 DFD decomposes ZENTRIX into its principal processing modules and data stores.

## Detailed data flow

```mermaid
flowchart TB
    HOST["Host System"]
    OP["System Operator"]

    P1(("1.0 Monitoring and Log Collection"))
    P2(("2.0 Anomaly Detection"))
    P3(("3.0 Trend Analysis and Prediction"))
    P4(("4.0 Root Cause Analysis"))
    P5(("5.0 Multi-Agent Orchestration"))
    P6(("6.0 Recovery Planning"))
    P7(("7.0 Recovery Execution and Verification"))

    D1[("D1 Telemetry Samples")]
    D2[("D2 Incident Records")]
    D3[("D3 Baselines and Calibration Data")]

    TEST["ZENTRIX Test Service"]

    HOST -->|"System metrics and logs"| P1
    P1 -->|"Telemetry samples"| D1
    P1 -->|"Current metrics and logs"| P2

    D1 -->|"Recent historical samples"| P3
    D3 -->|"Detector baseline"| P2

    P2 -->|"Detection findings"| P4
    P3 -->|"Trend and forecast results"| P4
    D2 -->|"Historical incident evidence"| P4

    P2 --> P5
    P3 --> P5
    P4 --> P5

    P5 -->|"Agent results"| P6
    P4 -->|"Probable diagnosis"| P6

    P4 -->|"Incident details"| D2
    P6 -->|"Recovery plan for review"| OP
    OP -->|"Explicit approval"| P7
    P7 -->|"Restart and health interaction"| TEST
    TEST -->|"Health response"| P7

    P7 -->|"Recovery verification result"| D2

    P2 -->|"Anomaly results"| OP
    P3 -->|"Trend information"| OP
    P4 -->|"Probable root cause"| OP
    P5 -->|"Combined agent analysis"| OP
    P7 -->|"Recovery result"| OP
```

## Process descriptions

| Process | Description |
|---|---|
| 1.0 Monitoring | Collects current system metrics and application logs. |
| 2.0 Anomaly Detection | Applies statistical baselines and thresholds to identify abnormal behaviour. |
| 3.0 Trend Analysis | Examines recent samples and estimates short-term resource trends. |
| 4.0 Root Cause Analysis | Uses metrics, logs and historical evidence to identify probable causes. |
| 5.0 Multi-Agent Orchestration | Coordinates five specialised Python agents sequentially. |
| 6.0 Recovery Planning | Generates a DRY_RUN recovery recommendation. |
| 7.0 Recovery Execution | Executes an approved test-service restart and checks service health. |

## Data stores

- D1: telemetry samples.
- D2: incident records.
- D3: detector baselines and calibration data.

The database is SQLite. The diagram represents logical data flow, not a claim that every module independently queries every data store.
