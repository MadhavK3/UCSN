# Indradhanu - Urban Climate Resilience Dashboard

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![Three.js](https://img.shields.io/badge/Three.js-000000?logo=threedotjs&logoColor=white)](https://threejs.org/)
[![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

## Video Demonstration

[Watch Here](https://youtu.be/6tekVWPuZZ4?si=EDNUr8Edz0fPgNkP)

---

## Screenshots

| Home | Analytics |
| --- | --- |
| ![UCSN home page](docs/screenshots/home.webp) | ![UCSN analytics dashboard](docs/screenshots/analytics.webp) |

### 3D Digital Twin

![Anand Vihar digital twin](docs/screenshots/digital-twin.webp)

---

## Overview

**Indradhanu** (UCSN) is a full-stack platform designed to enhance urban climate resilience. It integrates a 3D **Digital Twin** with an **AI/ML-powered backend** to simulate, monitor, and predict urban climate challenges.

City planners and administrators can visualize real-time data and forecast heat islands, air quality, flood risks, and energy patterns through an interactive 3D dashboard.

---

## Key Features

### 3D Digital Twin
Interactive Three.js-based replica of the city with:
- Building footprints and heights
- Road networks
- Environmental data overlays
- Real-time activity flows

### AI/ML Hub
- **Predictive Intelligence** for AQI, heatwaves, and flood risks
- **Anomaly Detection** for faulty or irregular sensor data
- **Carbon Tracker** for real-time carbon footprint analytics

### Simulation Engine
- Urban Heat Island simulations
- Traffic emissions and pollutant dispersion
- Coastal shielding and flood modeling
- Deterministic and AI-enhanced scenario generation

### Smart Alerting
Automated alerts via SMS, push notifications, and live Server-Sent Events (SSE) when environmental thresholds are crossed or scheduled reminders trigger.

### Interactive Analytics
Heatmaps, time-series plots, city overlays, and detailed drill-down analytics.

### Real-time Data Integration
Includes OpenWeatherMap, satellite data ingestion, and sensor-based updates.

---

## Tech Stack

### Frontend
- React 18 (Vite, TypeScript)
- Tailwind CSS
- Three.js / `@react-three/fiber` / `three-globe`
- Recharts
- Leaflet (`react-leaflet`)
- Zustand (State Management)

### Backend
- FastAPI
- SQLAlchemy (SQLite / PostgreSQL) and MongoDB
- APScheduler
- Scikit-learn
- Google Gemini Agents
- OpenWeatherMap API
- Twilio SMS Integration

---

## Quick Start (Windows)

### 1. Prerequisites
Install on your system:
- Python 3.8+
- Node.js (LTS)
- MongoDB (local service or cloud URI, if using MongoDB-backed features)

### 2. Configuration
Create a `.env` file in the repository root (`d:\proj\UCSN\.env` or `./.env`):

```env
OPENWEATHER_API_KEY=your_openweather_api_key
MONGO_URI=mongodb://localhost:27017/
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE=your_twilio_phone_number
```

### 3. Backend Installation
Run the automated PowerShell setup script:

```powershell
.\setup.ps1
```

This creates a Python virtual environment at `backend\.venv` and installs backend dependencies from `backend\requirements.txt`.

For the frontend, install Node dependencies separately:

```powershell
cd frontend
npm install
```

### 4. Start Application
Launch the backend server:

```powershell
.\start-backend.ps1
```

Launch the frontend development server in another terminal:

```powershell
.\start-frontend.ps1
```

- **Frontend:** [http://localhost:5173](http://localhost:5173)
- **Backend API Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Project Structure

```text
UCSN/
├── backend/
│   ├── app/
│   │   ├── models/           # Database models
│   │   ├── services/         # Background services (scheduler, notifications)
│   │   ├── viewmodels/       # Business logic and simulation engines
│   │   │   ├── ai/           # AI agents and recommendations
│   │   │   ├── alerting/     # SMS and push alerting
│   │   │   ├── digital_twin/ # 3D models and scenario runners
│   │   │   ├── ingestion/    # OpenWeather and satellite ingestion
│   │   │   ├── ml/           # ML models for forecasting and anomalies
│   │   │   └── storage/      # Database helpers
│   │   └── views/            # API routes
│   ├── tests/                # Backend pytest suite
│   ├── main.py               # FastAPI entry point
│   └── requirements.txt      # Backend dependencies
├── docs/
│   ├── ARCHITECTURE.md       # System architecture and data flow
│   └── DEVELOPMENT.md        # Local development, testing, and linting guide
├── frontend/
│   ├── src/
│   │   ├── components/       # Charts, maps, 3D scenes, UI components
│   │   ├── pages/            # Dashboard, simulation, and feature pages
│   │   ├── services/         # API client
│   │   └── state/            # Zustand global state
│   └── package.json          # Frontend dependencies
├── setup.ps1                 # Backend setup script
├── start-backend.ps1         # Backend start script
└── start-frontend.ps1        # Frontend start script
```

---

## Documentation

- [System Architecture](docs/ARCHITECTURE.md)
- [Development Guide](docs/DEVELOPMENT.md)
- [Security Policy](SECURITY.md)

---

## Troubleshooting

### Missing Modules
Run `.\setup.ps1` again to reinstall backend dependencies.

### Port Conflicts
Ensure ports **8000** (Backend) and **5173** (Frontend) are free.

### MongoDB Errors
Confirm your MongoDB service is running or your cloud URI in `.env` is correct.

### Environment Variables
Verify your `.env` file exists in the repository root and contains valid keys.

---

## Team

- Madhav Khobare
- Om Bharambe
- Atharva Lokhande
- Sidhant Mattoo

---

## License

See [LICENSE](LICENSE) and [NOTICE](NOTICE). Separate dependency license reports are provided in `licenses-backend.json` and `licenses-frontend.json`.
