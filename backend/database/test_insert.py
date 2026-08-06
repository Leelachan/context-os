from datetime import datetime

from database.session_repository import save_session

sample_session = {
    "application": "Code.exe",
    "friendly_name": "Visual Studio Code",
    "window_title": "Testing PostgreSQL Insert",
    "start_time": datetime.now(),
    "end_time": datetime.now(),
    "duration_seconds": 0.5,
}

save_session(sample_session)

print("✅ Session inserted successfully!")