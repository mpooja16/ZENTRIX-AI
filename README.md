# ZENTRIX AI

**An Intelligent Software Monitoring, Anomaly Detection, Root Cause Analysis and Controlled Recovery Framework**

ZENTRIX AI is a research prototype designed to monitor system resources, detect abnormal behaviour, analyse application logs, investigate probable incident causes and support controlled recovery operations.

It integrates live telemetry monitoring, statistical anomaly detection, rule-based diagnosis, evidence correlation, trend estimation, historical incident analysis and approval-gated recovery execution in an interactive dashboard.

## 1. Project Overview

Modern software systems can experience resource exhaustion, application errors and unexpected performance degradation. Identifying these issues and determining their probable causes can be time-consuming.

ZENTRIX AI addresses this challenge through a centralised monitoring and incident diagnosis framework.

### Main Objectives

- Monitor CPU, memory, disk and network utilisation.
- Detect abnormal system behaviour.
- Analyse application logs for errors and warnings.
- Identify probable root causes of incidents.
- Correlate system metrics with application log evidence.
- Compare current incidents with historical incidents.
- Estimate resource usage trends.
- Recommend safe recovery actions.
- Execute explicitly approved recovery on an isolated test service.
- Verify service availability after recovery.

## 2. Key Features

### Live System Monitoring
Collects host resource metrics using Python and psutil.

### Statistical Anomaly Detection
Identifies unusual resource utilisation using statistical reference values and predefined thresholds.

### Application Log Intelligence
Analyses configured application logs to identify errors, warnings and recurring patterns.

### Root Cause Analysis
Uses rule-based diagnostic logic to identify probable causes based on telemetry and application log evidence.

### Evidence Correlation
Identifies co-occurring resource anomalies and application errors to support incident investigation. Correlation does not establish causality.

### Trend Estimation
Analyses recent telemetry samples to estimate rising, falling and stable resource trends.

### Historical Incident Intelligence
Compares current incidents with previously stored incidents using root-cause and recurring error-pattern matching.

### Safe Recovery Planning
Generates recommended recovery actions using DRY_RUN planning. Recommendations do not automatically modify the system.

### Controlled Recovery Execution
Provides an explicitly approved recovery operation restricted to the dedicated ZENTRIX test service running on localhost:8010.

### Recovery Verification
Checks the isolated test service health after a restart and verifies whether the service has become available again.

The separate incident recovery verification feature also compares incident-time and current resource metrics. Metric improvement alone does not establish that a recovery action caused the improvement.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| FastAPI | Backend REST API |
| Streamlit | Interactive monitoring dashboard |
| psutil | System resource monitoring |
| SQLite | Incident and telemetry storage |
| pytest | Automated testing |
| Requests | API communication and health verification |
| PowerShell | Windows execution environment |
| Uvicorn | ASGI application server |

## 4. System Architecture

ZENTRIX AI follows a modular architecture.

```text
                 ZENTRIX AI
                      |
          +-----------+-----------+
          |                       |
     FastAPI Backend        Streamlit Dashboard
          |                       |
          +-----------+-----------+
                      |
             Monitoring Layer
                      |
             Telemetry Collection
                      |
          +-----------+-----------+
          |                       |
    Anomaly Detection       Log Intelligence
          |                       |
          +-----------+-----------+
                      |
              Diagnosis Engine
                      |
          +-----------+-----------+
          |                       |
    Evidence Correlation   Historical Analysis
          |                       |
          +-----------+-----------+
                      |
               Trend Analysis
                      |
               Recovery Planner
                      |
           Operator Approval Gate
                      |
          Isolated Test Service
                      |
             Health Verification
                      |
               SQLite Storage
```

## 5. Project Structure

```text
ZENTRIX-AI/
|
|-- app/
|   |-- api/
|   |-- detection/
|   |-- diagnosis/
|   |-- log_monitoring/
|   |-- monitoring/
|   |-- prediction/
|   |-- recovery/
|   |   |-- executor.py
|   |   |-- planner.py
|   |   |-- test_service/
|   |-- services/
|   |-- storage/
|   |-- config.py
|   |-- schemas.py
|   |-- dashboard.py
|
|-- data/
|   |-- logs/
|
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- TEST_PLAN.md
|
|-- research/
|   |-- LITERATURE_REVIEW.md
|
|-- tests/
|
|-- requirements.txt
|-- README.md
```

## 6. Installation and Setup

### Requirements

- Windows 10/11, macOS or Linux
- Python 3.12 recommended
- Visual Studio Code
- Git

### Windows PowerShell

Navigate to the project directory.

Create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 7. Running the Application

The application uses three separate services for the complete demonstration.

### Terminal 1: FastAPI Backend

```powershell
python -m uvicorn app.api.main:app --host 127.0.0.1 --port 8001
```

API documentation:

http://127.0.0.1:8001/docs

### Terminal 2: Isolated Recovery Test Service

```powershell
python -m uvicorn app.recovery.test_service.app:app --host 127.0.0.1 --port 8010
```

Test service health:

http://127.0.0.1:8010/health

### Terminal 3: Streamlit Dashboard

```powershell
python -m streamlit run app/dashboard.py --server.address 127.0.0.1 --server.port 8501
```

Dashboard:

http://localhost:8501

Keep all three services running during the complete recovery demonstration.

## 8. Recovery Demonstration

The controlled recovery feature demonstrates a restricted recovery workflow.

1. Start the FastAPI backend.
2. Start the isolated test service.
3. Open the Streamlit dashboard.
4. Navigate to Controlled Recovery Execution.
5. Approve the recovery operation.
6. ZENTRIX identifies the dedicated test-service process.
7. The approved test service is restarted.
8. The system checks the service health endpoint.
9. A successful restart returns `restarted_and_verified`.

The recovery executor is restricted to the dedicated local test service on port 8010. It does not restart the main ZENTRIX API, arbitrary processes or production services.

## 9. Testing

Run the complete automated test suite:

```powershell
python -m pytest -q
```

The current verified test result is:

**16 passed, 3 warnings.**

Test coverage includes:

- API health and metrics endpoints.
- Incident analysis and history.
- Statistical anomaly detection.
- Root cause diagnosis.
- Recovery planning.
- Recovery verification.
- Operator approval validation.
- Test-service process identification.
- Rejection of unrelated processes.

The three warnings are dependency/framework deprecation warnings and do not indicate test failures.

## 10. Safety and Limitations

ZENTRIX AI is a research prototype and is not a production-ready autonomous remediation platform.

Current implementation limitations:

- Anomaly detection uses statistical reference values, not a trained machine-learning model.
- Trend estimation uses explainable threshold and telemetry comparison logic.
- Root cause diagnosis uses predefined rules and heuristics.
- Evidence correlation identifies co-occurring events, not proven causal relationships.
- Historical incident comparison uses rule-based matching, not semantic similarity.
- Application log analysis uses the configured log source.
- Recovery recommendations operate in DRY_RUN mode.
- Actual recovery execution is restricted to an explicitly approved isolated test service.
- Recovery verification does not prove that an action caused an improvement.
- Calibration and model-based evaluation remain future work.

The project prioritises explainability, restricted execution and operator approval.

## 11. Future Enhancements

- Calibrate anomaly detection using representative telemetry datasets.
- Evaluate detection performance using precision, recall and F1-score.
- Improve trend estimation with larger historical datasets.
- Introduce structured log ingestion.
- Develop dependency-aware root cause analysis.
- Improve historical incident similarity analysis.
- Extend policy-controlled recovery in isolated environments.
- Improve recovery audit trails and verification.
- Explore trained machine-learning models for anomaly detection.

## 12. Research Documentation

Additional documentation:

- `docs/ARCHITECTURE.md` — System architecture.
- `docs/TEST_PLAN.md` — Testing strategy and test cases.
- `research/LITERATURE_REVIEW.md` — Research background and related work.

---

**ZENTRIX AI | Final Year Research Project | B.Tech Artificial Intelligence and Data Science**