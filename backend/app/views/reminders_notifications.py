import asyncio
from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.database import Notification, Reminder, get_db
from app.services.notifications_service import broadcast_event, subscribe, unsubscribe

router = APIRouter(tags=["Reminders & Notifications"])


class ReminderCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    message: str = ""
    severity: str = Field(default="info", pattern="^(info|warning|critical)$")
    remind_at: datetime


class ReminderOut(BaseModel):
    id: int
    title: str
    message: str
    severity: str
    remind_at: datetime
    is_sent: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class NotificationCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    message: str = ""
    severity: str = Field(default="info", pattern="^(info|warning|critical)$")


class NotificationOut(BaseModel):
    id: int
    title: str
    message: str
    severity: str
    is_read: bool
    created_at: datetime

    model_config = {"from_attributes": True}


@router.get("/reminders", response_model=List[ReminderOut])
def list_reminders(db: Session = Depends(get_db)):
    return db.query(Reminder).order_by(Reminder.remind_at.asc()).all()


@router.post("/reminders", response_model=ReminderOut, status_code=201)
def create_reminder(payload: ReminderCreate, db: Session = Depends(get_db)):
    rem = Reminder(
        title=payload.title,
        message=payload.message,
        severity=payload.severity,
        remind_at=payload.remind_at,
    )
    db.add(rem)
    db.commit()
    db.refresh(rem)
    return rem


@router.delete("/reminders/{reminder_id}", status_code=204)
def delete_reminder(reminder_id: int, db: Session = Depends(get_db)):
    rem = db.query(Reminder).filter(Reminder.id == reminder_id).first()
    if not rem:
        raise HTTPException(status_code=404, detail="Reminder not found")
    db.delete(rem)
    db.commit()


@router.get("/notifications", response_model=List[NotificationOut])
def list_notifications(db: Session = Depends(get_db)):
    return db.query(Notification).order_by(Notification.created_at.desc()).limit(100).all()


@router.post("/notifications", response_model=NotificationOut, status_code=201)
def create_notification(payload: NotificationCreate, db: Session = Depends(get_db)):
    notif = Notification(
        title=payload.title,
        message=payload.message,
        severity=payload.severity,
    )
    db.add(notif)
    db.commit()
    db.refresh(notif)
    broadcast_event(
        {
            "id": notif.id,
            "title": notif.title,
            "message": notif.message,
            "severity": notif.severity,
            "is_read": notif.is_read,
            "created_at": notif.created_at.isoformat(),
        }
    )
    return notif


@router.patch("/notifications/{notification_id}/read", response_model=NotificationOut)
def mark_notification_read(notification_id: int, db: Session = Depends(get_db)):
    notif = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    notif.is_read = True
    db.commit()
    db.refresh(notif)
    return notif


@router.get("/notifications/stream")
async def stream_notifications(request: Request):
    queue = subscribe()

    async def event_generator():
        try:
            while True:
                if await request.is_disconnected():
                    break
                try:
                    data = await asyncio.wait_for(queue.get(), timeout=15.0)
                    yield f"data: {data}\n\n"
                except asyncio.TimeoutError:
                    yield ": keepalive\n\n"
        finally:
            unsubscribe(queue)

    return StreamingResponse(event_generator(), media_type="text/event-stream")
