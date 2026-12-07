from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient
from main import app


def test_reminders_crud():
    with TestClient(app) as client:
        remind_at = (datetime.now(timezone.utc) + timedelta(minutes=10)).isoformat()
        res = client.post(
            "/api/reminders",
            json={
                "title": "Grid Check",
                "message": "Inspect substation telemetry",
                "severity": "warning",
                "remind_at": remind_at,
            },
        )
        assert res.status_code == 201
        created = res.json()
        assert created["title"] == "Grid Check"
        assert created["is_sent"] is False

        list_res = client.get("/api/reminders")
        assert list_res.status_code == 200
        assert any(r["id"] == created["id"] for r in list_res.json())

        del_res = client.delete(f"/api/reminders/{created['id']}")
        assert del_res.status_code == 204


def test_notifications_create_and_mark_read():
    with TestClient(app) as client:
        res = client.post(
            "/api/notifications",
            json={
                "title": "Heatwave Alert",
                "message": "Sector 4 temperature threshold exceeded",
                "severity": "critical",
            },
        )
        assert res.status_code == 201
        notif = res.json()
        assert notif["is_read"] is False

        read_res = client.patch(f"/api/notifications/{notif['id']}/read")
        assert read_res.status_code == 200
        assert read_res.json()["is_read"] is True
