import json
from pathlib import Path

SESSION_LOG = Path("sessions.jsonl")


def log_session(session):
    # Ignore empty window titles
    if not session["window_title"].strip():
        return

    # Ignore very short sessions
    if session["duration_seconds"] < 2:
        return

    with open(SESSION_LOG, "a", encoding="utf-8") as file:
        json.dump(session, file, default=str)
        file.write("\n")