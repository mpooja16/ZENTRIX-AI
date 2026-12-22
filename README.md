# 🛡️ ZENTRIX AI

### Intelligent Software Reliability Monitoring, Anomaly Detection, Root Cause Analysis & Controlled Recovery

**Monitor · Detect · Diagnose · Recover · Verify**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-TypeScript-61DAFB?logo=react&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)

ZENTRIX AI is a software reliability monitoring platform that integrates system telemetry collection, statistical anomaly detection, application log analysis, heuristic root cause diagnosis and operator-approved recovery into a unified dashboard.

Built using **React, TypeScript, Python and FastAPI**, the platform helps identify abnormal system behaviour, investigate potential incidents and verify controlled recovery operations.

---

## 1. Project Overview

Modern software systems can experience resource exhaustion, performance degradation, application errors and service interruptions.

Investigating these problems often requires engineers to examine system metrics, application logs and recovery procedures independently.

ZENTRIX AI brings these activities together through a structured reliability workflow:

1. Collect system resource telemetry.
2. Detect abnormal resource behaviour.
3. Analyse configured application logs.
4. Investigate probable incident causes.
5. Record and manage incidents.
6. Generate recovery recommendations.
7. Execute recovery after operator approval.
8. Verify service health after recovery.

## 2. Core Features

| Feature | Technical Description |
|---|---|
| System Monitoring | Collects CPU, memory, disk and network I/O telemetry. |
| Statistical Anomaly Detection | Evaluates resource behaviour using statistical reference values, thresholds and anomaly scores. |
| Application Log Analysis | Analyses configured application logs using keyword-based detection. |
| Root Cause Analysis | Uses heuristic diagnosis to identify probable incident causes. |
| Evidence Correlation | Examines telemetry anomalies and application log evidence together. |
| Trend Analysis | Evaluates recent resource patterns and identifies rising, falling and stable trends. |
| Incident Management | Maintains persistent incident records with severity filtering, search and detailed investigation. |
| Recovery Planning | Generates recovery recommendations in DRY_RUN mode. |
| Controlled Recovery | Supports operator-approved restart of an isolated local test service. |
| Recovery Verification | Checks service health following an approved restart. |

## 3. System Architecture

```mermaid
flowchart TD
    A[System Resources] --> B[Telemetry Collector]
    C[Application Logs] --> D[Log Analyzer]

    B --> E[Statistical Anomaly Detector]
    B --> F[Trend Analysis]

    E --> G[Diagnosis Engine]
    D --> G
    F --> G

    G --> H[Incident Management]
    H --> I[(SQLite Database)]

    G --> J[Recovery Planner]
    J --> K[DRY_RUN Recommendation]
    K --> L[Operator Approval]
    L --> M[Isolated Test Service]
    M --> N[Health Verification]

    O[React + TypeScript Dashboard] <-->|REST API| P[FastAPI Backend]

    P --> B
    P --> D
    P --> E
    P --> F
    P --> G
    P --> H
    P --> J
```

## 4. Technology Stack

| Technology | Role |
|---|---|
| Python 3.12 | Backend development |
| FastAPI | REST API framework |
| React | Frontend dashboard |
| TypeScript | Type-safe frontend development |
| Vite | Frontend development and production build |
| SQLite | Persistent data storage |
| psutil | System resource and network I/O collection |
| Axios | Frontend API communication |
| Recharts | Dashboard visualisation library |
| pytest | Backend testing |
| Uvicorn | ASGI application server |
| Streamlit | Legacy dashboard interface |

## 5. Dashboard Preview

### Overview
![ZENTRIX AI Overview](screenshots/overview.png)

### Incident Management
![ZENTRIX AI Incidents](screenshots/incidents.png)

### Analytics
![ZENTRIX AI Analytics](screenshots/analytics.png)

### Recovery
![ZENTRIX AI Recovery](screenshots/recovery.png)

---

## 6. Application Modules

### Overview
- Backend connectivity status.
- Current CPU, memory and disk metrics.
- System status and recent incidents.
- Automatic dashboard data refresh.

### Incidents
- Incident listing and persistence.
- Severity-based filtering.
- Incident search.
- Detailed incident investigation.
- Probable cause and recovery recommendation display.

### Analytics
- Current resource utilisation.
- Live monitoring information from the backend.

### Recovery
- Recovery recommendation display.
- DRY_RUN planning.
- Operator-approved test-service restart.
- Post-recovery health verification.

## 7. Backend API

The FastAPI backend exposes endpoints for monitoring, incident management, calibration and recovery.

| Endpoint | Function |
|---|---|
| `/health` | Backend health status |
| `/metrics/current` | Current system telemetry |
| `/trends/current` | Resource trend analysis |
| `/incidents` | Retrieve incident records |
| `/incidents/analyze` | Analyse current system conditions |
| `/incidents/{id}` | Retrieve individual incident details |
| `/recovery/verify/{id}` | Verify recovery status |
| `/recovery/execute-test-service` | Execute approved test-service recovery |

Additional calibration endpoints support baseline collection and approval workflows.

**Interactive API documentation:**

`http://127.0.0.1:8001/docs`

## 8. Project Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/mpooja16/ZENTRIX-AI.git
cd ZENTRIX-AI
```

### Step 2: Create a virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install backend dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Start the backend server

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Backend URL:

`http://127.0.0.1:8001`

### Step 5: Install frontend dependencies

Open a separate terminal:

```powershell
cd frontend
npm install
```

### Step 6: Start the frontend

```powershell
npm run dev
```

Frontend URL:

`http://localhost:5173`

The Vite development proxy forwards `/api` requests to the FastAPI backend.

## 9. Testing and Validation

### Backend tests

From the project root:

```powershell
python -m pytest -q
```

### Frontend linting

From the frontend directory:

```powershell
npm run lint
```

### Production build

```powershell
npm run build
```

These checks help validate backend functionality, frontend code quality and production build readiness.

## 10. Recovery Safety and Execution

ZENTRIX AI separates recovery planning from recovery execution to maintain operator control.

**DRY_RUN mode**
- Generates recovery recommendations.
- Does not modify system processes or services.

**Operator-approved recovery**
- Requires explicit operator confirmation.
- Restarts only the dedicated local ZENTRIX test service.
- Performs a health check after restart.

The current recovery implementation is designed for an isolated test environment and does not perform autonomous recovery on production infrastructure.

## 11. Implementation Scope and Limitations

The current implementation focuses on statistical monitoring, heuristic diagnosis and controlled recovery.

- Anomaly detection uses statistical methods rather than a trained machine-learning model.
- Root cause analysis identifies probable causes rather than establishing proven causality.
- Network monitoring collects bytes sent and received; it does not calculate network utilisation percentage.
- Application log analysis uses configured keyword-based detection.
- Analytics currently displays live resource values rather than historical visual charts.
- Recovery execution is restricted to an isolated local test service.

## 12. Future Enhancements

Potential extensions include:

- Trained machine-learning anomaly detection.
- Historical telemetry visualisation.
- LLM-assisted incident investigation.
- Multi-agent diagnostic orchestration.
- Explainable AI-based incident analysis.
- Distributed infrastructure monitoring.
- Integration with external observability platforms.

These are proposed enhancements and are not part of the current implementation.

## 13. License

This project is licensed under the **Apache License 2.0**.

Copyright 2026 M POOJA.

See the [LICENSE](LICENSE) file for the complete license terms.

---

**ZENTRIX AI — Intelligent Software Reliability Platform**

[GitHub Repository](https://github.com/mpooja16/ZENTRIX-AI)