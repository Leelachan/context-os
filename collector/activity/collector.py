import win32gui
import win32process
import psutil

from datetime import datetime

from activity.models import ActivityEvent


def get_current_activity() -> ActivityEvent:
    # Get the handle of the currently active window
    hwnd = win32gui.GetForegroundWindow()

    # Get the window title
    window_title = win32gui.GetWindowText(hwnd)

    # Get the process ID of the active window
    _, process_id = win32process.GetWindowThreadProcessId(hwnd)

    # Get the process name
    process = psutil.Process(process_id)
    application = process.name()

    # Create and return an ActivityEvent
    return ActivityEvent(
        application=application,
        window_title=window_title,
        timestamp=datetime.now()
    )