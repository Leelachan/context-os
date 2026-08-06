from datetime import datetime


class SessionManager:
    def __init__(self):
        self.current_session = None

    def start_session(self, activity):
        self.current_session = {
            "application": activity.application,
            "window_title": activity.window_title,
            "start_time": activity.timestamp,
        }

    def end_session(self, activity):
        if self.current_session is None:
            return None

        session = self.current_session.copy()
        session["end_time"] = activity.timestamp

        duration = (
            activity.timestamp - session["start_time"]
        ).total_seconds()

        session["duration_seconds"] = round(duration, 2)

        self.current_session = None

        return session