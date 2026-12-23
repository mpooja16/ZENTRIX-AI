# 03 - Frontend API Integration

## 1. Overview

ZENTRIX uses Axios for HTTP communication between the React frontend and FastAPI backend.

File: frontend/src/services/api.ts

## 2. Axios Configuration

- Base URL: /api
- Default timeout: 15 seconds
- Content-Type: application/json
- Multi-agent analysis timeout: 60 seconds

## 3. Development Proxy

The Vite development server forwards requests beginning with /api to:

http://127.0.0.1:8001

The proxy removes the /api prefix before forwarding the request.

This allows the frontend to use relative API paths.

## 4. API Endpoint Mapping

| Frontend method | HTTP request | Purpose |
|---|---|---|
| health() | GET /health | Backend health |
| currentMetrics() | GET /metrics/current | Current telemetry |
| currentTrend() | GET /trends/current | Trend analysis |
| incidents() | GET /incidents | Incident listing |
| incidentDetail(id) | GET /incidents/{id} | Incident details |
| analyze() | POST /incidents/analyze | Standard system analysis |
| multiAgentAnalyze() | POST /ai-agents/analyze | Multi-agent analysis |
| calibrationStatus() | GET /calibration/status | Calibration status |
| executeTestServiceRecovery() | POST /recovery/execute-test-service | Controlled test-service restart |
| verifyRecovery(id) | GET /recovery/verify/{id} | Incident metric verification |

## 5. API Usage by Page

- Overview: health, current metrics, incidents and standard analysis.
- Incidents: incident listing and incident details.
- Analytics: receives current metrics from the parent application.
- Recovery: incident listing, incident details and test-service recovery.
- AI Agents: multi-agent analysis.

## 6. Error Handling

The frontend handles request failures through component-level error states.

Examples include:

- Backend connection errors.
- Failed incident retrieval.
- Failed incident detail retrieval.
- Failed multi-agent analysis.
- Failed recovery execution.

## 7. Security and Recovery Boundary

The recovery request sends operator_confirmed: true after the user accepts the browser confirmation.

The backend remains responsible for enforcing the recovery operation and its safety restrictions. The frontend confirmation is not a replacement for backend-side approval validation.
