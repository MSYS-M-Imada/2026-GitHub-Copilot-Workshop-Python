from datetime import datetime, date


class PomodoroStore:
    def __init__(self):
        self.sessions = []

    def add_session(self, duration_minutes):
        self.sessions.append({
            "completed_at": datetime.now(),
            "duration_minutes": duration_minutes,
        })

    def get_today_stats(self):
        today = date.today()
        today_sessions = [
            s for s in self.sessions
            if s["completed_at"].date() == today
        ]
        return {
            "count": len(today_sessions),
            "total_minutes": sum(s["duration_minutes"] for s in today_sessions),
        }

    def reset(self):
        self.sessions.clear()
