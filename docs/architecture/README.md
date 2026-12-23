# ZENTRIX AI — Architecture Documentation

## Project
**ZENTRIX AI – Intelligent Software Reliability Monitoring, Anomaly Detection, Root Cause Analysis and Controlled Recovery System**

## Architecture diagrams

| No. | Document | Purpose |
|---|---|---|
| 01 | System Architecture | Overall layered architecture |
| 02 | DFD Level 0 | External entities and system boundary |
| 03 | DFD Level 1 | Internal processing and data stores |
| 04 | Multi-Agent Architecture | Five agents and sequential orchestration |
| 05 | Recovery Sequence | Operator-approved recovery workflow |
| 06 | Use Case Diagram | Operator interactions |

## Technology stack

- Frontend: React, TypeScript, Vite
- Backend: Python, FastAPI
- Monitoring: psutil and application log reader
- Detection: Directional statistical anomaly detection
- Prediction: Short-horizon linear trend extrapolation
- Diagnosis: Heuristic and evidence-based probable root cause analysis
- Agent coordination: Python orchestrator and shared context dictionary
- Database: SQLite
- Recovery: Operator-approved isolated test-service restart and health verification

## Implementation boundaries

ZENTRIX uses statistical detection and short-term trend extrapolation. It does not currently use a trained ML failure-prediction model or an LLM-powered agent framework. Root cause results are probable diagnoses, not proof of causality. Recovery is restricted to the dedicated test service and requires operator approval.

## Diagram index

See the six numbered Markdown documents in this directory.
