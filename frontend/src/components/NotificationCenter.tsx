import React, { useEffect, useState } from "react";
import { Bell, Check, Clock, Plus, Trash2, X } from "lucide-react";

interface NotificationItem {
  id: number;
  title: string;
  message: string;
  severity: "info" | "warning" | "critical";
  is_read: boolean;
  created_at: string;
}

interface ReminderItem {
  id: number;
  title: string;
  message: string;
  severity: "info" | "warning" | "critical";
  remind_at: string;
  is_sent: boolean;
}

const API_BASE =
  (import.meta as unknown as { env?: { VITE_API_URL?: string } }).env?.VITE_API_URL ||
  "http://127.0.0.1:8000/api";

export const NotificationCenter: React.FC = () => {
  const [open, setOpen] = useState(false);
  const [tab, setTab] = useState<"notifications" | "reminders">("notifications");
  const [notifications, setNotifications] = useState<NotificationItem[]>([]);
  const [reminders, setReminders] = useState<ReminderItem[]>([]);
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");
  const [remindAt, setRemindAt] = useState("");

  const unreadCount = notifications.filter((n) => !n.is_read).length;

  useEffect(() => {
    fetch(`${API_BASE}/notifications`)
      .then((r) => (r.ok ? r.json() : []))
      .then(setNotifications)
      .catch(() => {});

    fetch(`${API_BASE}/reminders`)
      .then((r) => (r.ok ? r.json() : []))
      .then(setReminders)
      .catch(() => {});

    const es = new EventSource(`${API_BASE}/notifications/stream`);
    es.onmessage = (event) => {
      try {
        const item: NotificationItem = JSON.parse(event.data);
        setNotifications((prev) => [item, ...prev]);
        if ("Notification" in window && Notification.permission === "granted") {
          new Notification(item.title, { body: item.message });
        }
      } catch {
        // ignore keepalive or malformed frames
      }
    };
    return () => es.close();
  }, []);

  const markRead = async (id: number) => {
    const res = await fetch(`${API_BASE}/notifications/${id}/read`, { method: "PATCH" });
    if (res.ok) {
      setNotifications((prev) => prev.map((n) => (n.id === id ? { ...n, is_read: true } : n)));
    }
  };

  const createReminder = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!title || !remindAt) return;
    const res = await fetch(`${API_BASE}/reminders`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title,
        message,
        severity: "info",
        remind_at: new Date(remindAt).toISOString(),
      }),
    });
    if (res.ok) {
      const created: ReminderItem = await res.json();
      setReminders((prev) => [...prev, created]);
      setTitle("");
      setMessage("");
      setRemindAt("");
    }
  };

  const deleteReminder = async (id: number) => {
    const res = await fetch(`${API_BASE}/reminders/${id}`, { method: "DELETE" });
    if (res.ok) {
      setReminders((prev) => prev.filter((r) => r.id !== id));
    }
  };

  return (
    <div className="relative">
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        className="relative p-2 rounded-lg bg-slate-800/80 hover:bg-slate-700 text-slate-200 border border-slate-700 transition"
        aria-label="Notifications and Reminders"
      >
        <Bell className="w-5 h-5" />
        {unreadCount > 0 && (
          <span className="absolute -top-1 -right-1 px-1.5 py-0.5 text-xs font-bold rounded-full bg-rose-500 text-white">
            {unreadCount}
          </span>
        )}
      </button>

      {open && (
        <div className="absolute right-0 mt-2 w-96 rounded-xl bg-slate-900 border border-slate-700 shadow-2xl z-50 overflow-hidden text-slate-100">
          <div className="flex items-center justify-between px-4 py-3 border-b border-slate-800">
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setTab("notifications")}
                className={`px-3 py-1 rounded-md text-sm font-medium ${
                  tab === "notifications" ? "bg-cyan-600 text-white" : "text-slate-400 hover:text-white"
                }`}
              >
                Alerts ({unreadCount})
              </button>
              <button
                type="button"
                onClick={() => setTab("reminders")}
                className={`px-3 py-1 rounded-md text-sm font-medium ${
                  tab === "reminders" ? "bg-cyan-600 text-white" : "text-slate-400 hover:text-white"
                }`}
              >
                Reminders ({reminders.length})
              </button>
            </div>
            <button type="button" onClick={() => setOpen(false)} className="text-slate-400 hover:text-white">
              <X className="w-4 h-4" />
            </button>
          </div>

          {tab === "notifications" ? (
            <div className="max-h-80 overflow-y-auto divide-y divide-slate-800">
              {notifications.length === 0 ? (
                <p className="p-4 text-sm text-slate-400 text-center">No notifications yet.</p>
              ) : (
                notifications.map((n) => (
                  <div key={n.id} className={`p-3 flex items-start justify-between gap-2 ${n.is_read ? "opacity-60" : ""}`}>
                    <div>
                      <p className="text-sm font-semibold">{n.title}</p>
                      {n.message && <p className="text-xs text-slate-400 mt-0.5">{n.message}</p>}
                    </div>
                    {!n.is_read && (
                      <button
                        type="button"
                        onClick={() => markRead(n.id)}
                        className="p-1 text-cyan-400 hover:text-cyan-300"
                        title="Mark as read"
                      >
                        <Check className="w-4 h-4" />
                      </button>
                    )}
                  </div>
                ))
              )}
            </div>
          ) : (
            <div className="p-3 space-y-3">
              <form onSubmit={createReminder} className="space-y-2 border-b border-slate-800 pb-3">
                <input
                  type="text"
                  placeholder="Reminder title"
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                  className="w-full px-2.5 py-1.5 text-sm rounded bg-slate-800 border border-slate-700 text-white"
                  required
                />
                <input
                  type="text"
                  placeholder="Details (optional)"
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  className="w-full px-2.5 py-1.5 text-sm rounded bg-slate-800 border border-slate-700 text-white"
                />
                <div className="flex gap-2">
                  <input
                    type="datetime-local"
                    value={remindAt}
                    onChange={(e) => setRemindAt(e.target.value)}
                    className="flex-1 px-2.5 py-1.5 text-sm rounded bg-slate-800 border border-slate-700 text-white"
                    required
                  />
                  <button
                    type="submit"
                    className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white text-sm font-medium flex items-center gap-1"
                  >
                    <Plus className="w-4 h-4" /> Add
                  </button>
                </div>
              </form>
              <div className="max-h-48 overflow-y-auto space-y-2">
                {reminders.map((r) => (
                  <div key={r.id} className="flex items-center justify-between p-2 rounded bg-slate-800/60 text-sm">
                    <div className="flex items-center gap-2">
                      <Clock className="w-4 h-4 text-cyan-400" />
                      <div>
                        <p className="font-medium">{r.title}</p>
                        <p className="text-xs text-slate-400">{new Date(r.remind_at).toLocaleString()}</p>
                      </div>
                    </div>
                    <button type="button" onClick={() => deleteReminder(r.id)} className="text-rose-400 hover:text-rose-300">
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
