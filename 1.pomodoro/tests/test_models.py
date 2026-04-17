from datetime import datetime, timedelta
from unittest.mock import patch

from models import PomodoroStore


class TestPomodoroStore:
    def setup_method(self):
        self.store = PomodoroStore()

    # --- add_session ---

    def test_add_session_stores_entry(self):
        self.store.add_session(25)
        assert len(self.store.sessions) == 1
        assert self.store.sessions[0]["duration_minutes"] == 25

    def test_add_session_records_completed_at(self):
        before = datetime.now()
        self.store.add_session(25)
        after = datetime.now()
        completed_at = self.store.sessions[0]["completed_at"]
        assert before <= completed_at <= after

    def test_add_multiple_sessions(self):
        self.store.add_session(25)
        self.store.add_session(25)
        self.store.add_session(25)
        assert len(self.store.sessions) == 3

    # --- get_today_stats ---

    def test_get_today_stats_empty(self):
        stats = self.store.get_today_stats()
        assert stats == {"count": 0, "total_minutes": 0}

    def test_get_today_stats_with_sessions(self):
        self.store.add_session(25)
        self.store.add_session(25)
        stats = self.store.get_today_stats()
        assert stats == {"count": 2, "total_minutes": 50}

    def test_get_today_stats_excludes_yesterday(self):
        yesterday = datetime.now() - timedelta(days=1)
        self.store.sessions.append({
            "completed_at": yesterday,
            "duration_minutes": 25,
        })
        self.store.add_session(25)
        stats = self.store.get_today_stats()
        assert stats == {"count": 1, "total_minutes": 25}

    def test_get_today_stats_different_durations(self):
        self.store.add_session(25)
        self.store.add_session(15)
        stats = self.store.get_today_stats()
        assert stats == {"count": 2, "total_minutes": 40}

    # --- reset ---

    def test_reset_clears_all_sessions(self):
        self.store.add_session(25)
        self.store.add_session(25)
        self.store.reset()
        assert len(self.store.sessions) == 0

    def test_get_today_stats_after_reset(self):
        self.store.add_session(25)
        self.store.reset()
        stats = self.store.get_today_stats()
        assert stats == {"count": 0, "total_minutes": 0}
