# ZENTRIX AI – System Architecture

## 1. Overview

ZENTRIX AI is a research prototype for intelligent software monitoring, anomaly detection, incident diagnosis and safe recovery planning.

The application follows a modular architecture in which monitoring data and application logs are analysed by separate components. Their outputs are combined to generate incident diagnosis, evidence correlation, historical comparison and recovery recommendations.

## 2. System Architecture

The application consists of the following layers:

1. **Monitoring Layer:** Collects live host resource metrics using psutil.
2. **Detection Layer:** Identifies abnormal resource behaviour using statistical deviations and configured thresholds.
3. **Log Intelligence Layer:** Reads configured application logs and identifies errors, warnings and recurring error patterns.
4. **Diagnosis Layer:** Applies predefined rules to identify probable incident causes.
5. **Correlation Layer:** Identifies co-occurring resource anomalies and application log errors.
6. **Trend Estimation Layer:** Compares recent telemetry samples to estimate resource trends.
7. **Historical Intelligence Layer:** Compares the current incident with stored incidents using root-cause and recurring error-pattern matching.
8. **Recovery Planning Layer:** Generates recommended actions without executing system changes.
9. **Verification Layer:** Compares incident-time metrics with current metrics to assess observed resource conditions.
10. **Storage Layer:** Persists incident snapshots in SQLite.
11. **Presentation Layer:** Displays monitoring and diagnostic results through Streamlit.
12. **API Layer:** Exposes application functionality through FastAPI.

## 3. Processing Pipeline

### Step 1: Monitoring

File: `app/monitoring/collector.py`

Collects:
- CPU utilisation
- Memory utilisation
- Disk utilisation
- Network counters

### Step 2: Anomaly Detection

File: `app/detection/anomaly.py`

Uses a statistical anomaly detection approach based on:
- Initial reference means and standard deviations.
- Metric deviation scores.
- Configured critical thresholds.

The implementation does not use a trained Isolation Forest model.

### Step 3: Application Log Intelligence

Files:
- `app/log_monitoring/collector.py`
- `app/log_monitoring/analyzer.py`

Collects configured application log entries and identifies:
- Error events.
- Warning events.
- Recurring error messages.

### Step 4: Root Cause Diagnosis

File: `app/diagnosis/engine.py`

Uses predefined diagnostic rules to identify probable causes based on system metrics and detection results.

### Step 5: Evidence Correlation

File: `app/diagnosis/correlation.py`

Identifies relationships between resource anomalies and application log errors.

The current approach identifies co-occurrence and does not establish causal relationships.

### Step 6: Trend Estimation

File: `app/prediction/trend.py`

Uses recent telemetry samples and first-to-last metric comparisons to estimate whether resource usage is rising, falling or stable.

This is a heuristic approach, not a trained forecasting model.

### Step 7: Historical Incident Intelligence

File: `app/diagnosis/historical.py`

Compares the current incident against previously stored incidents using matching primary causes and recurring application error patterns.

### Step 8: Recovery Planning

File: `app/recovery/planner.py`

Generates recommendations based on incident severity and probable causes.

The planner operates in DRY_RUN mode and does not execute recovery commands.

### Step 9: Recovery Verification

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

Verification is observational only. It does not prove that a recovery action was executed or caused a change.

## 4. Data Storage

File: `app/storage/database.py`

SQLite stores incident analysis snapshots for historical comparison and incident retrieval.

Database location:

`data/zentrix.db`

## 5. API Layer

File: `app/api/main.py`

The FastAPI backend exposes endpoints for:
- API health.
- Current system metrics.
- Incident analysis.
- Incident history.
- Individual incident retrieval.
- Recovery verification.

API documentation is available through `/docs`.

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
- Recent incident history.

## 7. Current Limitations

- Statistical detection uses initial reference values that require calibration.
- Diagnosis is based on predefined rules.
- Correlation identifies co-occurrence, not causality.
- Trend estimation is a simple comparison heuristic.
- Historical matching is rule-based, not semantic similarity.
- Log analysis uses the configured application log source.
- No distributed tracing or service dependency graph is implemented.
- Recovery actions are not automatically executed.
- Verification cannot establish causal recovery success.

## 8. Future Enhancements

- Calibrate anomaly detection using representative telemetry.
- Develop more advanced time-series forecasting.
- Introduce structured log ingestion.
- Improve root cause analysis using dependency-aware evidence.
- Develop more advanced historical incident similarity methods.
- Add secure, policy-controlled recovery execution in an isolated test environment.
- Improve recovery audit trails and verification.

---

**ZENTRIX AI | System Architecture | Research Prototype**