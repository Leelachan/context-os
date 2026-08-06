import sys
from pathlib import Path

# Allow collector to import the backend package
sys.path.append(str(Path(__file__).resolve().parents[1] / "backend"))

import time

from activity.collector import get_current_activity
from activity.logger import log_activity
from activity.session import SessionManager
from activity.session_logger import log_session

from database.session_repository import save_session


def main():
    previous_activity = None
    session_manager = SessionManager()

    print("==========================================")
    print("   ContextOS Activity Collector Started")
    print("==========================================")
    print("Watching for activity changes...\n")

    while True:
        current_activity = get_current_activity()

        if (
            previous_activity is None
            or current_activity.application != previous_activity.application
            or current_activity.window_title != previous_activity.window_title
        ):

            # First activity
            if previous_activity is None:
                session_manager.start_session(current_activity)

            else:
                session = session_manager.end_session(current_activity)

                if session is not None:

                    print("\nSession Ended")
                    print(session)

                    # Save locally
                    log_session(session)

                    # Save to PostgreSQL
                    save_session(session)

                # Start next session
                session_manager.start_session(current_activity)

            print("=" * 60)
            print(f"Application : {current_activity.application}")
            print(f"Window Title: {current_activity.window_title}")
            print(f"Timestamp   : {current_activity.timestamp}")

            log_activity(current_activity)

            previous_activity = current_activity

        time.sleep(2)


if __name__ == "__main__":
    main()