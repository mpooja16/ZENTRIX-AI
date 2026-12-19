# ZENTRIX AI

**An Intelligent Software Monitoring, Anomaly Detection, Root Cause Analysis and Safe Recovery Planning System**

ZENTRIX AI is a research prototype designed to monitor host resources, identify abnormal system behaviour, analyse application logs, investigate probable causes of incidents and recommend safe recovery actions.

The system combines live system telemetry, statistical anomaly detection, rule-based diagnosis, evidence correlation, historical incident comparison and observational recovery verification.

## 1. Project Overview

Software systems can experience resource-related problems, application errors and unexpected performance changes. Identifying these issues and investigating their possible causes can take time.

ZENTRIX AI aims to simplify this process through a centralised monitoring and diagnostic dashboard.

### Main Objectives

- Monitor CPU, memory, disk and network usage.
- Identify abnormal resource utilisation.
- Analyse application log errors and warnings.
- Identify probable incident root causes.
- Correlate system metrics with application log evidence.
- Compare current incidents with historical incidents.
- Recommend safe recovery actions.
- Observe current metrics to assess recovery status.

## 2. Key Features

### Live System Monitoring
Collects real-time host metrics using Python and psutil.

### Statistical Anomaly Detection
Uses statistical deviations from initial reference values and critical thresholds to identify abnormal resource behaviour.

### Application Log Intelligence
Analyses application log entries and identifies errors, warnings and recurring error patterns using keyword-based rules.

### Root Cause Analysis
Uses rule-based diagnosis to identify probable causes based on resource utilisation and application log evidence.

### Evidence Correlation
Identifies co-occurring resource anomalies and application errors to support further investigation. Correlation does not establish causality.

### Trend Estimation
Uses recent telemetry samples and first-to-last comparisons to estimate resource trends.

### Historical Incident Intelligence
Compares current incidents with previously stored incidents using root-cause and recurring error-pattern matching.

### Safe Recovery Planning
Generates recommended recovery actions in DRY_RUN mode. No system changes are performed.

### Recovery Verification
Compares incident-time resource metrics with current metrics and reports whether the original resource issue remains high, has improved or whether a new issue has appeared.

Recovery verification is observational and does not confirm that a recovery action was executed.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| FastAPI | Backend API |
| Streamlit | Interactive dashboard |
| psutil | Host resource monitoring |
| SQLite | Incident storage |
| pytest | Automated testing |
| PowerShell | Windows execution |

## 4. Project Architecture

```text
ZENTRIX-AI/
│
├── app/
│   ├── api/
│   │   └── main.py
│   ├── detection/
│   │   └── anomaly.py
│   ├── diagnosis/
│   │   ├── engine.py
│   │   ├── correlation.py
│   │   └── historical.py
│   ├── log_monitoring/
│   │   ├── collector.py
│   │   └── analyzer.py
│   ├── monitoring/
│   │   └── collector.py
│   ├── prediction/
│   │   └── trend.py
│   ├── recovery/
│   │   └── planner.py
│   ├── services/
│   │   └── analyzer.py
│   ├── storage/
│   │   └── database.py
│   ├── config.py
│   ├── schemas.py
│   └── dashboard.py
│
├── data/
│   └── logs/
│       └── application.log
│
├── docs/
│   ├── ARCHITECTURE.md
│   └── TEST_PLAN.md
│
├── research/
│   └── LITERATURE_REVIEW.md
│
├── tests/
│
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Requirements

- Windows 10/11, macOS or Linux
- Python 3.12 recommended
- Visual Studio Code
- Git

### Windows PowerShell Setup

Clone or open the project repository and navigate to its root folder.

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

## 6. Running the Application

Open two terminals in the project directory and activate the virtual environment in both.

### Terminal 1: Start FastAPI Backend

```powershell
python -m uvicorn app.api.main:app --host 127.0.0.1 --port 8001
```

API documentation:

http://127.0.0.1:8001/docs

### Terminal 2: Start Streamlit Dashboard

```powershell
python -m streamlit run app/dashboard.py --server.address 127.0.0.1 --server.port 8501
```

Dashboard:

http://127.0.0.1:8501

## 7. Testing

Run the complete automated test suite:

```powershell
python -m pytest tests/ -v
```

The current test suite contains 12 passing tests covering:

- API health and metrics endpoints.
- Incident analysis and history.
- Statistical anomaly detection.
- Root cause diagnosis.
- Dry-run recovery planning.
- Recovery verification scenarios.

## 8. Safety and Limitations

ZENTRIX AI is a research prototype and not a production-ready autonomous monitoring or remediation platform.

Current implementation limitations:

- Anomaly detection uses statistical reference values, not a trained machine-learning model.
- Trend estimation uses a first-to-last comparison heuristic.
- Root cause analysis and evidence correlation use predefined rules.
- Historical comparison uses matching root causes and recurring error messages, not semantic similarity.
- Application log analysis uses the configured sample log source.
- Recovery recommendations are not automatically executed.
- Recovery verification observes metric changes but cannot establish that an action caused an improvement.

No processes are terminated, services restarted or machine settings modified by the recovery planner.

## 9. Future Enhancements

- Calibrate anomaly detection using representative telemetry datasets.
- Evaluate detection using precision, recall and F1-score.
- Improve trend estimation using larger historical datasets.
- Introduce structured log ingestion.
- Develop dependency-aware root cause analysis.
- Improve historical incident similarity analysis.
- Add secure, policy-controlled recovery execution in an isolated test environment.
- Improve recovery audit trails and verification.

## 10. Research Documentation

Additional project documentation:

- `docs/ARCHITECTURE.md` – System architecture.
- `docs/TEST_PLAN.md` – Testing strategy.
- `research/LITERATURE_REVIEW.md` – Research background.

---

**ZENTRIX AI | Final Year Research Project | B.Tech Artificial Intelligence and Data Science**