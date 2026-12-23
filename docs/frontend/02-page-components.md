# 02 - Frontend Page Components

## 1. Overview

The frontend contains five primary workspaces.

## 2. Overview Dashboard

File: App.tsx

Responsibilities:

- Displays CPU, memory and disk utilisation.
- Shows backend connectivity.
- Displays recent incident records.
- Provides a manual Run AI Analysis action.
- Shows the timestamp of the latest telemetry.
- Refreshes dashboard data every 10 seconds.

The dashboard displays up to eight recent incidents from the retrieved records.

## 3. Incident Management

File: pages/Incidents.tsx

Responsibilities:

- Retrieves up to 100 incident records.
- Filters incidents by severity.
- Searches incidents by ID.
- Displays incident timestamps and severity.
- Retrieves detailed incident information when a record is selected.
- Displays metrics captured during analysis.
- Shows probable diagnosis and confidence information.
- Displays recommended recovery actions and safety notes.

Incident details are retrieved separately through the incident detail API.

## 4. Performance Analytics

File: pages/Analytics.tsx

Responsibilities:

- Displays CPU utilisation.
- Displays memory utilisation.
- Displays disk utilisation.
- Uses progress indicators to represent resource utilisation.

The current Analytics page presents current metrics. It does not implement historical chart visualisation.

## 5. Recovery Workspace

File: pages/Recovery.tsx

Responsibilities:

- Loads the latest saved incident and recovery plan.
- Displays severity and probable primary cause.
- Displays recovery mode and recommended actions.
- Shows approval requirements and execution status.
- Requests operator confirmation before restarting the dedicated test service.
- Displays the backend execution result.

The restart operation is restricted to the dedicated ZENTRIX test service on localhost port 8010.

## 6. AI Agent Orchestration Workspace

File: pages/AIAgents.tsx

The page displays five specialised Python agent components:

| Agent | Responsibility |
|---|---|
| Monitoring Agent | Collects and organises telemetry |
| Anomaly Detection Agent | Identifies unusual behaviour |
| Prediction Agent | Estimates short-term metric trends |
| Root Cause Analysis Agent | Investigates probable causes |
| Recovery Planning Agent | Creates an approval-gated plan |

The page invokes the multi-agent analysis endpoint and displays the returned reports.

### Forecast Display

The frontend displays CPU, memory and disk forecast values when supplied by the backend.

These are short-horizon linear trend estimates, not trained machine-learning predictions or guaranteed failure predictions.

### Diagnosis and Recovery

The page displays the probable primary cause, confidence score, recovery mode, execution status and operator approval requirement.

## 7. Execution Model

The frontend initiates multi-agent analysis through a user action. The backend coordinates the specialised components and returns their reports.

The frontend displays the returned results; it does not independently execute the agent logic.
