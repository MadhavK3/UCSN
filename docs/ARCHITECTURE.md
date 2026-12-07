# UCSN System Architecture

## Overview
UCSN is a full-stack Climate Resilience Grid & Digital Twin platform built with:
- **Backend**: FastAPI, SQLAlchemy (SQLite/PostgreSQL), APScheduler, Server-Sent Events (SSE)
- **Frontend**: React 18, TypeScript, Vite, TailwindCSS, Zustand, Three.js (`three-globe`), Leaflet, Recharts

## High-Level Data Flow

```mermaid
flowchart LR
    UI["React + Three.js / Leaflet UI"] <-->|REST + SSE| API["FastAPI Backend"]
    API <--> DB[("SQLAlchemy DB (SQLite / PostgreSQL)")]
    SCHED["APScheduler"] -->|Triggers Due Reminders| API
    SCHED -->|Persists Alerts| DB
    API -->|Live Stream| UI
```

## Key Subsystems
1. **Digital Twin & Telemetry**: Real-time node state, resilience scoring, and spatial visualization.
2. **Reminders Engine**: Persistent scheduled reminders stored in SQLite/PostgreSQL and executed by `APScheduler`.
3. **Notifications Stream**: Live SSE endpoint (`/api/notifications/stream`) pushing alert events to the frontend Notification Center.
4. **CI/CD & Security**: GitHub Actions (`ci.yml`, `codeql.yml`, `release.yml`), Dependabot, and `SECURITY.md`.
