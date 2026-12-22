# 🛡️ ZENTRIX AI

### Intelligent Software Reliability Monitoring, Anomaly Detection, Root Cause Analysis & Controlled Recovery

\<p align="center">   \<strong>Monitor. Detect. Diagnose. Recover. Verify.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12-blue?logo=python\&logoColor=white)" alt="Python 3.12" />   \<img src="[https://img.shields.io/badge/React-TypeScript-61DAFB?logo=react&logoColor=black](https://img.shields.io/badge/React-TypeScript-61DAFB?logo=react\&logoColor=black)" alt="React TypeScript" />   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi\&logoColor=white)" alt="FastAPI" />   \<img src="[https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite\&logoColor=white)" alt="SQLite" />   \<img src="[https://img.shields.io/badge/License-Apache%202.0-green.svg](https://img.shields.io/badge/License-Apache%202.0-green.svg)" alt="Apache 2.0 License" /> \</p>

ZENTRIX AI is an intelligent software reliability monitoring platform designed to monitor system resources, detect statistical anomalies, analyse application logs, identify probable incident causes and support human-approved recovery.

It combines a React-based dashboard with a Python FastAPI backend to provide a unified environment for system monitoring, incident investigation and controlled recovery.


---

## 1. Problem Statement

Software systems can experience resource exhaustion, abnormal performance, application errors and service interruptions.

Traditional monitoring tools often require engineers to investigate metrics, logs and recovery procedures separately.

ZENTRIX AI aims to bring these activities into one workflow:

- Monitor system resource behaviour.
- Identify abnormal resource patterns.
- Analyse configured application logs.
- Investigate probable incident causes.
- Review historical incident information.
- Recommend controlled recovery actions.
- Verify service health after an approved recovery operation.

## 2. Key Features

| Module                | Implementation                                                    |
| --------------------- | ----------------------------------------------------------------- |
| Live Monitoring       | CPU, memory, disk and network I/O telemetry collection            |
| Anomaly Detection     | Statistical reference values, thresholds and anomaly scoring      |
| Log Analysis          | Keyword-based application log analysis                            |
| Root Cause Analysis   | Heuristic diagnosis using telemetry and log evidence              |
| Evidence Correlation  | Identifies co-occurring anomalies and application errors          |
| Trend Estimation      | Analyses recent telemetry for rising, falling and stable patterns |
| Incident Management   | Persistent incident records, severity filters and investigation   |
| Recovery Planning     | DRY_RUN recommendations                                           |
| Controlled Recovery   | Operator-approved restart of an isolated test service             |
| Recovery Verification | Post-restart health check                                         |

**Important implementation details:**

- Anomaly detection is statistical, not a trained machine-learning model.
- Root cause analysis is heuristic and identifies probable causes, not proven causality.
- Network monitoring collects bytes sent and received; it is not presented as a network utilisation percentage.
- Recovery execution is restricted to the dedicated local test service.

## 3. System Architecture

```mermaid
flowchart TD
    A[System Resources] --> B[Telemetry Collector]
    A2[Application Logs] --> C[Log Analyzer]

    B --> D[Statistical Anomaly Detector]
    B --> E[Trend Analysis]

    D --> F[Diagnosis Engine]
    C --> F
    E --> F

    F --> G[Incident Management]
    G --> H[SQLite Database]

    F --> I[Recovery Planner]
    I --> J[DRY_RUN Recommendations]
    J --> K[Operator Approval]
    K --> L[Isolated Test Service]
    L --> M[Health Verification]

    N[React + TypeScript Dashboard] <-->|REST API| O[FastAPI Backend]
    O --> B
    O --> C
    O --> F
    O --> G
    O --> I
```

## 4. Technology Stack

| Technology  | Purpose                                   |
| ----------- | ----------------------------------------- |
| Python 3.12 | Backend implementation                    |
| FastAPI     | REST API framework                        |
| React       | Frontend dashboard                        |
| TypeScript  | Frontend development                      |
| Vite        | Frontend development and build            |
| SQLite      | Persistent incident and telemetry storage |
| psutil      | Host resource and network I/O collection  |
| Axios       | API communication                         |
| Recharts    | Dashboard visualisation                   |
| pytest      | Backend testing                           |
| Uvicorn     | ASGI server                               |
| Streamlit   | Legacy dashboard                          |

## 5. Application Modules

### Overview

Displays backend connectivity, current resource metrics, system status and recent incidents.

### Incidents

Provides incident records, severity filtering, incident search and detailed investigation.

### Analytics

Displays current system resource utilisation through the monitoring API.

### Recovery

Displays recovery recommendations, DRY_RUN plans and the operator-approved test-service restart workflow.

## 6. API Overview

The FastAPI backend exposes monitoring, incident, calibration and recovery endpoints.

| Endpoint                         | Purpose                                |
| -------------------------------- | -------------------------------------- |
| `/health`                        | Backend health status                  |
| `/metrics/current`               | Current system telemetry               |
| `/trends/current`                | Current resource trend analysis        |
| `/incidents`                     | Retrieve recorded incidents            |
| `/incidents/analyze`             | Analyse current system conditions      |
| `/incidents/{id}`                | Retrieve incident details              |
| `/recovery/verify/{id}`          | Verify recovery status                 |
| `/recovery/execute-test-service` | Execute approved test-service recovery |

Interactive API documentation:

`http://127.0.0.1:8001/docs`

## 7. Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git

### Step 1 – Clone the repository

```bash
git clone https://github.com/mpooja16/ZENTRIX-AI.git
cd ZENTRIX-AI
```

### Step 2 – Create and activate a Python environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3 – Install backend dependencies

```powershell
pip install -r requirements.txt
```

### Step 4 – Start the FastAPI backend

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Backend:

`http://127.0.0.1:8001`

### Step 5 – Start the React frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

The Vite development proxy forwards `/api` requests to the backend.

## 8. Testing and Validation

Run backend tests:

```powershell
python -m pytest -q
```

Run frontend lint:

```powershell
cd frontend
npm run lint
```

Build the frontend:

```powershell
npm run build
```

The project has previously passed 16 backend tests, frontend linting and a production build. Re-run these commands after making changes to confirm the current state.

## 9. Recovery Safety

ZENTRIX AI separates recovery recommendations from recovery execution.

**DRY_RUN mode**

- Generates recovery recommendations.
- Does not modify system processes or services.

**Approved recovery mode**

- Requires explicit operator confirmation.
- Restarts only the dedicated ZENTRIX test service on `localhost:8010`.
- Performs a health verification after restart.

This prototype does not perform autonomous recovery on production infrastructure.

## 10. Research Scope and Limitations

Current implementation focuses on statistical monitoring, heuristic diagnosis and controlled recovery.

The following are potential future enhancements, not currently implemented features:

- Trained machine-learning anomaly detection.
- Historical visual analytics dashboards.
- LLM-based incident reasoning.
- Multi-agent diagnosis and orchestration.
- Production-grade distributed monitoring.
- Integration with external observability platforms.

## 11. Future Scope

- Improve anomaly detection through trained models.
- Introduce richer historical telemetry visualisation.
- Improve diagnostic accuracy using contextual evidence.
- Extend monitoring to distributed application environments.
- Explore explainable AI-assisted incident investigation.

## 12. License

This project is licensed under the Apache License 2.0. See the [LICENSE](LICENSE) file for details.

---
\<p align="center">   \<strong>ZENTRIX AI\</strong>\<br/>   Intelligent Software Reliability Platform \</p>

\<p align="center">   \<a href="[https://github.com/mpooja16/ZENTRIX-AI](https://github.com/mpooja16/ZENTRIX-AI)">GitHub Repository\</a> \</p>
