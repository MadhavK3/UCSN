import asyncio
import json
from datetime import datetime, timezone
from typing import Set
from apscheduler.schedulers.background import BackgroundScheduler
from app.database import Notification, Reminder, SessionLocal

_subscribers: Set[asyncio.Queue] = set()
_scheduler: BackgroundScheduler | None = None


def subscribe() -> asyncio.Queue:
    q: asyncio.Queue = asyncio.Queue()
    _subscribers.add(q)
    return q


def unsubscribe(q: asyncio.Queue) -> None:
    _subscribers.discard(q)


def broadcast_event(payload: dict) -> None:
    data = json.dumps(payload)
    for q in list(_subscribers):
        try:
            q.put_nowait(data)
        except Exception:
            _subscribers.discard(q)


def process_due_reminders() -> None:
    """Check for due reminders in the DB, create notifications, and broadcast via SSE."""
    db = SessionLocal()
    try:
        now = datetime.now(timezone.utc)
        due = (
            db.query(Reminder)
            .filter(Reminder.is_sent.is_(False), Reminder.remind_at <= now)
            .all()
        )
        for rem in due:
            notif = Notification(
                title=f"Reminder: {rem.title}",
                message=rem.message,
                severity=rem.severity,
                is_read=False,
            )
            db.add(notif)
            rem.is_sent = True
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
    finally:
        db.close()


def start_scheduler() -> None:
    global _scheduler
    if _scheduler is None:
        _scheduler = BackgroundScheduler()
        _scheduler.add_job(process_due_reminders, "interval", seconds=5, id="due_reminders")
        _scheduler.start()


def stop_scheduler() -> None:
    global _scheduler
    if _scheduler is not None:
        _scheduler.shutdown(wait=False)
        _scheduler = None
