# 04 - Frontend-to-Backend Data Flow

## 1. Overview

The frontend communicates with the backend through Axios requests. The FastAPI backend performs monitoring, detection, diagnosis, prediction, incident management and recovery operations.

## 2. Dashboard Data Flow

```mermaid
sequenceDiagram
    actor User
    participant React as React Dashboard
    participant Axios as Axios Service
    participant API as FastAPI
    participant DB as SQLite

    User->>React: Open Overview
    React->>Axios: Request health, metrics and incidents
    Axios->>API: HTTP requests
    API->>DB: Retrieve persisted incident records
    DB-->>API: Incident records
    API-->>Axios: API responses
    Axios-->>React: Response data
    React-->>User: Render dashboard
```

The Overview dashboard repeats its data retrieval every 10 seconds.

## 3. Standard Analysis Flow

```mermaid
flowchart TD
    U[User clicks Run AI Analysis]
    U --> F[React calls analyze API]
    F --> API[POST /incidents/analyze]
    API --> M[Backend analysis service]
    M --> T[Collect telemetry and analyse system]
    T --> D[Detection and diagnosis]
    D --> P[Recovery planning]
    P --> DB[(Persist incident in SQLite)]
    DB --> R[Return analysis response]
    R --> UI[Refresh dashboard]
```

## 4. Multi-Agent Analysis Flow

```mermaid
flowchart TD
    U[User clicks Run Multi-Agent Analysis]
    U --> F[AIAgents.tsx]
    F --> API[POST /ai-agents/analyze]
    API --> O[Backend agent orchestrator]
    O --> M[Monitoring Agent]
    M --> D[Anomaly Detection Agent]
    D --> P[Prediction Agent]
    P --> RCA[Root Cause Analysis Agent]
    RCA --> R[Recovery Planning Agent]
    R --> OUT[Combined agent reports]
    OUT --> UI[React displays reports]
```

The five specialised components are coordinated by the backend through a shared analysis context. The frontend triggers the workflow and renders its results.

## 5. Recovery Execution Flow

```mermaid
sequenceDiagram
    actor Operator
    participant UI as React Recovery Page
    participant API as FastAPI
    participant Service as Test Service

    Operator->>UI: Approve restart
    UI->>Operator: Browser confirmation
    Operator->>UI: Confirm
    UI->>API: POST recovery endpoint
    API->>API: Validate operator confirmation
    API->>Service: Restart dedicated test service
    Service-->>API: Health response
    API-->>UI: Execution result
    UI-->>Operator: Display recovery status
```

The operation is restricted to the dedicated local test service. It does not restart arbitrary production services.

## 6. Data Responsibility

| Layer | Responsibility |
|---|---|
| React components | User interface and interaction |
| Axios service | HTTP request configuration |
| Vite proxy | Development request forwarding |
| FastAPI | Backend API and business logic |
| Agent orchestrator | Sequential coordination of specialist components |
| SQLite | Persistent incident and telemetry records |
| Test service | Isolated recovery execution target |

## 7. Important Implementation Limitations

- The frontend does not perform anomaly detection itself.
- The frontend does not execute the multi-agent reasoning components.
- Forecasts are short-horizon linear estimates.
- Diagnosis provides probable causes based on available evidence.
- Recovery requires operator confirmation and backend approval checks.
- The recovery test operation targets the dedicated local test service.
