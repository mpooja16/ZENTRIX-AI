# ZENTRIX AI – System Architecture

## 1. Overview

ZENTRIX AI is a modular software reliability monitoring and incident diagnosis research prototype.

It monitors host resources, detects abnormal behaviour, analyses application logs, identifies probable incident causes, estimates resource trends and supports controlled recovery of an isolated test service.

The system uses FastAPI for backend services, Streamlit for dashboard presentation and SQLite for incident storage.

## 2. High-Level Architecture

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
              Telemetry Collector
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
              Operator Approval
                      |
             Recovery Executor
                      |
            Isolated Test Service
                      |
             Health Verification
                      |
               SQLite Storage
```

## 3. Architectural Layers

1. **Monitoring Layer:** Collects host resource metrics using psutil.
2. **Detection Layer:** Identifies abnormal resource behaviour using statistical deviations and configured thresholds.
3. **Log Intelligence Layer:** Analyses configured application logs for errors, warnings and recurring patterns.
4. **Diagnosis Layer:** Uses predefined diagnostic rules to identify probable incident causes.
5. **Correlation Layer:** Identifies co-occurring resource anomalies and application log errors.
6. **Trend Estimation Layer:** Analyses recent telemetry samples to estimate resource trends.
7. **Historical Intelligence Layer:** Compares current incidents with previously stored incidents.
8. **Recovery Planning Layer:** Generates recommended recovery actions in DRY_RUN mode.
9. **Recovery Execution Layer:** Performs a restricted restart of the dedicated test service following explicit operator approval.
10. **Verification Layer:** Checks service health after the controlled restart and separately evaluates observed resource conditions.
11. **Storage Layer:** Persists incident information and telemetry snapshots in SQLite.
12. **Presentation Layer:** Displays system status and diagnostic information through Streamlit.
13. **API Layer:** Exposes monitoring, analysis and recovery functionality through FastAPI.

## 4. Processing Pipeline

### Step 1: System Monitoring

File: `app/monitoring/collector.py`

Collects:
- CPU utilisation
- Memory utilisation
- Disk utilisation
- Network counters

### Step 2: Anomaly Detection

File: `app/detection/anomaly.py`

Uses statistical detection based on:
- Initial reference means and standard deviations.
- Metric deviation scores.
- Configured resource thresholds.

The current implementation does not use a trained Isolation Forest model.

### Step 3: Application Log Intelligence

Files:
- `app/log_monitoring/collector.py`
- `app/log_monitoring/analyzer.py`

Analyses configured application log entries and identifies error events, warning events and recurring error messages.

### Step 4: Root Cause Diagnosis

File: `app/diagnosis/engine.py`

Applies predefined diagnostic rules to identify probable incident causes based on system metrics and detection results.

### Step 5: Evidence Correlation

File: `app/diagnosis/correlation.py`

Identifies co-occurring resource anomalies and application log errors to support incident investigation.

The current implementation does not establish proven causal relationships.

### Step 6: Trend Estimation

File: `app/prediction/trend.py`

Analyses recent telemetry samples and compares metric values to estimate whether resource utilisation is rising, falling or stable.

This is an explainable heuristic approach rather than a trained forecasting model.

### Step 7: Historical Incident Intelligence

File: `app/diagnosis/historical.py`

Compares current incidents with stored incidents using primary-cause and recurring application error-pattern matching.

### Step 8: Recovery Planning

File: `app/recovery/planner.py`

Generates recovery recommendations based on incident severity and probable causes.

The planner uses DRY_RUN mode. It does not directly execute system changes.

### Step 9: Controlled Recovery Execution

File: `app/recovery/executor.py`

The recovery executor implements a restricted recovery workflow for the isolated ZENTRIX test service.

Process:

1. Receives an explicit operator approval.
2. Identifies the dedicated test-service process.
3. Rejects execution if approval is missing or the target process cannot be identified.
4. Terminates the identified test-service process.
5. Starts the test service again on `127.0.0.1:8010`.
6. Checks the health endpoint.
7. Returns the recovery execution status.

The executor is restricted to the dedicated test service. It does not restart the main ZENTRIX API, arbitrary processes or production services.

### Step 10: Recovery Verification

File: `app/api/main.py`

Endpoint:

`GET /recovery/verify/{incident_id}`

Compares the incident's original CPU, memory and disk measurements with current measurements.

Possible results include:
- `improved`
- `not_recovered`
- `new_issue_detected`
- `improved_with_new_issue`
- `inconclusive`

This endpoint provides observational resource verification. It does not establish that a recovery action caused an improvement.

The isolated test-service executor also performs a separate HTTP health check after restarting the service.

### Step 11: Data Storage

File: `app/storage/database.py`

SQLite stores incident analysis snapshots and telemetry information used for incident retrieval and historical comparison.

Database location:

`data/zentrix.db`

## 5. API Layer

File: `app/api/main.py`

The FastAPI backend exposes functionality for:

- API health.
- Current system metrics.
- Incident analysis.
- Incident history.
- Individual incident retrieval.
- Recovery verification.
- Calibration operations.
- Controlled test-service recovery execution.

API documentation:

`http://127.0.0.1:8001/docs`

## 6. Dashboard Layer

File: `app/dashboard.py`

The Streamlit dashboard presents:

- API connection status.
- Current host metrics.
- Latest incident analysis.
- Anomaly detection results.
- Application log intelligence.
- Root cause analysis.
- Evidence correlation.
- Trend estimation.
- Historical incident intelligence.
- Recovery recommendations.
- Recovery verification.
- Controlled recovery execution.
- Recent incident history.

## 7. Safety Architecture

ZENTRIX AI separates recovery planning from recovery execution.

**Recovery planning:**
- Generates recommendations.
- Uses DRY_RUN mode.
- Does not automatically modify the system.

**Recovery execution:**
- Requires explicit operator approval.
- Targets only the dedicated isolated test service.
- Verifies the service health after restarting.
- Rejects unidentified target processes.

This separation reduces the risk of unintended system modifications in the research prototype.

## 8. Current Limitations

- Statistical detection requires representative reference data and calibration.
- Diagnosis is based on predefined rules and heuristics.
- Correlation identifies co-occurrence, not proven causality.
- Trend estimation is a telemetry comparison heuristic.
- Historical matching is rule-based, not semantic similarity.
- Log analysis uses the configured application log source.
- No distributed tracing or service dependency graph is implemented.
- Recovery execution is restricted to the isolated test service.
- Observational metric verification cannot establish causal recovery success.
- The system is not a production-ready autonomous remediation platform.

## 9. Future Enhancements

- Calibrate anomaly detection using representative telemetry.
- Evaluate detection using precision, recall and F1-score.
- Develop advanced time-series forecasting.
- Introduce structured log ingestion.
- Improve root cause analysis using dependency-aware evidence.
- Develop semantic historical incident similarity.
- Extend secure, policy-controlled recovery in isolated environments.
- Improve recovery audit trails and verification.

---

**ZENTRIX AI | System Architecture | Research Prototype**