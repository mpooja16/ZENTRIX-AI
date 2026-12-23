# 01 - Frontend Architecture

## 1. Overview

The ZENTRIX frontend is a React and TypeScript web application that provides a graphical workspace for monitoring system resources, reviewing incidents, examining telemetry forecasts, viewing diagnosis reports and managing controlled recovery.

## 2. Application Architecture

```mermaid
flowchart TB
    U[User] --> APP[React Application - App.tsx]

    APP --> O[Overview]
    APP --> I[Incidents]
    APP --> A[Analytics]
    APP --> R[Recovery]
    APP --> AI[AI Agents]

    O --> API[Axios API Service]
    I --> API
    A --> API
    R --> API
    AI --> API

    API --> V[Vite API Proxy]
    V --> B[FastAPI Backend]
    B --> DB[(SQLite Database)]
```

## 3. Main Application Responsibilities

The App.tsx component manages:

- Active page selection.
- Current system metrics.
- Recent incident records.
- Backend connection status.
- Dashboard loading state.
- Manual system analysis.
- Automatic dashboard refresh.

The application uses React state for UI updates and React effects for scheduled data retrieval.

## 4. Dashboard Refresh

The Overview dashboard retrieves:

- Backend health.
- Current telemetry metrics.
- Recent incident records.

These requests are issued together using Promise.all.

Dashboard data is refreshed every 10 seconds using setInterval.

## 5. Navigation

The sidebar provides five workspaces:

1. Overview
2. Incidents
3. Analytics
4. Recovery
5. AI Agents

Current page selection is controlled through React useState. The current implementation does not use URL-based React Router navigation.

## 6. Design Approach

The frontend separates page responsibilities into individual components. API communication is centralised in services/api.ts, reducing duplicated request configuration.
