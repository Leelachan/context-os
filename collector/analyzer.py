import json
from collections import defaultdict
from pathlib import Path

SESSION_LOG = Path("sessions.jsonl")

APP_NAMES = {
    "Code.exe": "💻 Visual Studio Code",
    "chrome.exe": "🌐 Google Chrome",
    "explorer.exe": "📁 File Explorer",
    "ApplicationFrameHost.exe": "🛍️ Microsoft Store",
}


def format_duration(seconds):
    seconds = int(seconds)

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60

    if hours > 0:
        return f"{hours} hr {minutes} min {seconds} sec"
    elif minutes > 0:
        return f"{minutes} min {seconds} sec"
    else:
        return f"{seconds} sec"


def analyze_sessions():
    totals = defaultdict(float)
    total_time = 0

    if not SESSION_LOG.exists():
        print("No session data found.")
        return

    with open(SESSION_LOG, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                session = json.loads(line)

                duration = session.get("duration_seconds", 0)
                app = session.get("application", "Unknown")

                totals[app] += duration
                total_time += duration

    print("=" * 50)
    print("         ContextOS Daily Summary")
    print("=" * 50)

    print("\n📊 Total Tracked Time")
    print(f"   {format_duration(total_time)}")

    print("\n🏆 Top Applications\n")

    sorted_apps = sorted(
        totals.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for index, (app, seconds) in enumerate(sorted_apps, start=1):
        friendly_name = APP_NAMES.get(app, app)

        print(f"{index}. {friendly_name}")
        print(f"   {format_duration(seconds)}\n")

    if sorted_apps:
        most_used = sorted_apps[0][0]

        print("=" * 50)
        print("🏆 Most Used Application\n")
        print(APP_NAMES.get(most_used, most_used))
        print("=" * 50)


if __name__ == "__main__":
    analyze_sessions()