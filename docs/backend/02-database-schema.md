# 02 — ZENTRIX AI Database Schema

## Overview

ZENTRIX uses SQLite for persistent storage of incident records, telemetry, approved healthy samples, detector baselines and calibration candidates.

Database initialization and data-access operations are implemented in:

`app/storage/database.py`

## Entity and table overview

```mermaid
erDiagram
    INCIDENTS {
        INTEGER id PK
        TEXT timestamp
        TEXT severity
        INTEGER is_anomaly
        TEXT payload_json
    }

    TELEMETRY_SAMPLES {
        INTEGER id PK
        TEXT timestamp
        TEXT metrics_json
    }

    HEALTHY_TELEMETRY_SAMPLES {
        INTEGER id PK
        TEXT timestamp
        TEXT metrics_json
    }

    DETECTOR_BASELINE {
        INTEGER id PK
        TEXT baseline_json
        INTEGER samples_used
        TEXT calibrated_at
    }

    CALIBRATION_CANDIDATES {
        INTEGER id PK
        TEXT timestamp
        TEXT metrics_json
        TEXT status
    }
```

The five tables are independently defined. The current schema does not declare foreign-key relationships between them.

## 1. incidents

Stores analysed incident information.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| timestamp | TEXT | Incident timestamp |
| severity | TEXT | Diagnosis severity |
| is_anomaly | INTEGER | Anomaly flag |
| payload_json | TEXT | Complete analysis payload encoded as JSON |

## 2. telemetry_samples

Stores collected system telemetry.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| timestamp | TEXT | Sample timestamp |
| metrics_json | TEXT | Collected metrics encoded as JSON |

## 3. healthy_telemetry_samples

Stores telemetry samples accepted as healthy for detector calibration.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| timestamp | TEXT | Sample timestamp |
| metrics_json | TEXT | Approved metrics encoded as JSON |

Healthy samples are saved through an operator-confirmed process or by approving an eligible calibration candidate.

## 4. detector_baseline

Stores the detector calibration baseline.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key, constrained to value 1 |
| baseline_json | TEXT | Calibrated baseline encoded as JSON |
| samples_used | INTEGER | Number of samples used |
| calibrated_at | TEXT | Calibration timestamp |

The fixed ID allows the application to maintain a single persisted baseline record.

## 5. calibration_candidates

Stores candidate telemetry awaiting an operator decision.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| timestamp | TEXT | Candidate timestamp |
| metrics_json | TEXT | Candidate metrics encoded as JSON |
| status | TEXT | Pending, approved or rejected |

The default candidate status is `pending`.

## Database operations

The persistence module provides operations for:

- Initializing database tables.
- Saving and retrieving telemetry samples.
- Saving operator-approved healthy samples.
- Saving and updating calibration candidates.
- Saving and retrieving detector baselines.
- Saving and retrieving incident records.

## Data integrity controls

- Database values are written using parameterized SQL statements.
- JSON payloads are serialized before storage and decoded when retrieved.
- Telemetry history and candidate retrieval use bounded limits.
- Healthy sample storage checks operator confirmation, required metrics and timestamp.
- Candidate approval updates the candidate status and adds its metrics to the healthy sample collection.
