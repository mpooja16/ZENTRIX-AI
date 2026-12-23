# 02 — Data Flow Diagram: Level 0

## Overview

The Level 0 Data Flow Diagram represents ZENTRIX AI as a single system and shows its interactions with external entities.

## Context diagram

```mermaid
flowchart LR
    OP["System Operator"]
    HOST["Host System"]
    SYS(("ZENTRIX AI<br/>Reliability Monitoring System"))
    TEST["ZENTRIX Test Service"]

    HOST -->|"CPU, memory, disk, network and logs"| SYS
    OP -->|"Analysis requests and recovery approval"| SYS
    SYS -->|"Metrics, alerts, incidents and recommendations"| OP
    SYS -->|"Health check and restart interaction"| TEST
    TEST -->|"Service health status"| SYS
    SYS -->|"Recovery outcome and verification"| OP
```

## External entities

- System Operator: requests analysis, views results and approves recovery actions.
- Host System: provides resource telemetry and application log information.
- ZENTRIX Test Service: isolated local service used to demonstrate controlled restart and health verification.

## System boundary

ZENTRIX processes the information received from the host, presents analysis to the operator and interacts with the dedicated test service when an approved recovery action is requested.

The test service is not an arbitrary production service.
