# ZENTRIX AI - Frontend Documentation

This directory documents the React and TypeScript frontend.

## Documentation

1. [Frontend Architecture](01-frontend-architecture.md)
2. [Page Components](02-page-components.md)
3. [API Integration](03-api-integration.md)
4. [Frontend-to-Backend Data Flow](04-data-flow.md)

## Technology Stack

- React
- TypeScript
- Vite
- Axios
- React Router is installed, but the current page navigation uses React state.
- Lucide React icons
- CSS

## Main Structure

```text
frontend/src/
├── App.tsx
├── App.css
├── main.tsx
├── index.css
├── services/
│   └── api.ts
└── pages/
    ├── AIAgents.tsx
    ├── Analytics.tsx
    ├── Incidents.tsx
    └── Recovery.tsx
```

The frontend communicates with the FastAPI backend through Axios and the Vite development proxy.
