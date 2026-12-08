# Development Guide

This guide covers local development, testing, linting, and building for the UCSN (Indradhanu) platform on Windows PowerShell.

## Prerequisites

- Python 3.8+
- Node.js (LTS)
- MongoDB (local service or cloud URI, if using MongoDB-backed features)

## Environment Setup

1. Create a `.env` file in the repository root:

```env
OPENWEATHER_API_KEY=your_openweather_api_key
MONGO_URI=mongodb://localhost:27017/
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE=your_twilio_phone_number
```

2. Set up the backend virtual environment and install dependencies:

```powershell
.\setup.ps1
```

3. Install frontend dependencies:

```powershell
cd frontend
npm install
```

## Running Locally

Start the backend (FastAPI with Uvicorn hot-reload on port 8000):

```powershell
.\start.ps1
```

Start the frontend (Vite dev server on port 5173):

```powershell
cd frontend
npm run dev
```

Interactive API documentation is available at [http://localhost:8000/docs](http://localhost:8000/docs) while the backend is running.

## Testing and Linting

### Backend

Run the pytest suite from `backend/`:

```powershell
cd backend
.\.venv\Scripts\python.exe -m pytest
```

Run Ruff for linting (configured in `backend/ruff.toml`):

```powershell
cd backend
.\.venv\Scripts\python.exe -m ruff check .
```

### Frontend

Run ESLint from `frontend/`:

```powershell
cd frontend
npm run lint
```

Run TypeScript type-checking and Vite production build:

```powershell
cd frontend
npm run build
```
