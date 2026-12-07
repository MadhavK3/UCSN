from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.services.notifications_service import start_scheduler, stop_scheduler
from app.views.reminders_notifications import router as reminders_notifications_router
from app.views.routes import router as api_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
	init_db()
	start_scheduler()
	try:
		yield
	finally:
		stop_scheduler()


app = FastAPI(title="UCSN Climate Resilience Backend", lifespan=lifespan)

# CORS: allow local frontend during development to make preflight (OPTIONS) requests
origins = [
	"http://localhost:5173",
	"http://127.0.0.1:5173",
	"http://localhost:5174",
	"http://127.0.0.1:5174",
]

app.add_middleware(
	CORSMiddleware,
	allow_origins=origins,
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")
app.include_router(reminders_notifications_router, prefix="/api")
