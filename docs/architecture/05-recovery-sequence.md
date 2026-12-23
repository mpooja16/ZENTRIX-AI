# 05 — Recovery Sequence Diagram

## Overview

The recovery workflow demonstrates controlled recovery through explicit operator approval, an isolated test service restart and a post-recovery health check.

## Sequence diagram

```mermaid
sequenceDiagram
    autonumber
    actor Operator
    participant UI as React Dashboard
    participant API as FastAPI Backend
    participant Planner as Recovery Planner
    participant Executor as Recovery Executor
    participant Service as ZENTRIX Test Service

    Operator->>UI: Open Recovery Workspace
    UI->>API: Request recovery information
    API->>Planner: Generate recovery plan
    Planner-->>API: Return DRY_RUN plan
    API-->>UI: Display plan
    UI-->>Operator: Show recommendation and approval option

    Operator->>UI: Approve and restart test service
    UI->>API: POST with operator_confirmed=true
    API->>Executor: Execute approved recovery
    Executor->>Service: Check and restart isolated service
    Service-->>Executor: Startup response
    Executor->>Service: Request health endpoint
    Service-->>Executor: Return health status

    alt Health verification successful
        Executor-->>API: Restarted and verified
        API-->>UI: Recovery success
        UI-->>Operator: Test service is healthy
    else Health verification unsuccessful
        Executor-->>API: Verification failure
        API-->>UI: Recovery failure result
        UI-->>Operator: Display verification failure
    end
```

## Recovery stages

1. Incident information is reviewed.
2. The recovery planner creates a DRY_RUN plan.
3. The dashboard presents the recommendation.
4. The operator explicitly approves the restart.
5. The executor restarts the dedicated local test service.
6. The executor checks the service health endpoint.
7. The result is returned to the dashboard.

## Safety boundary

Recovery requires explicit operator confirmation. The implementation is designed to demonstrate restarting the dedicated ZENTRIX test service on localhost:8010. It does not claim automatic recovery of arbitrary production services.
