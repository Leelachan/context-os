from fastapi import APIRouter

from database.session_repository import get_all_sessions

router = APIRouter()


@router.get("/summary")
def analytics_summary():

    sessions = get_all_sessions()

    total_sessions = len(sessions)

    total_time = sum(
        session["duration_seconds"]
        for session in sessions
    )

    app_totals = {}

    for session in sessions:

        app = session["friendly_name"]

        app_totals[app] = (
            app_totals.get(app, 0)
            + session["duration_seconds"]
        )

    top_apps = sorted(
        app_totals.items(),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    most_used = top_apps[0][0] if top_apps else None

    return {
        "total_sessions": total_sessions,
        "total_time_seconds": round(total_time, 2),
        "most_used_application": most_used,
        "top_5_applications": [
            {
                "application": app,
                "time_seconds": round(seconds, 2)
            }
            for app, seconds in top_apps
        ]
    }


@router.get("/timeline")
def activity_timeline():

    sessions = get_all_sessions()

    timeline = []

    for session in sessions:

        timeline.append({
            "application": session["friendly_name"],
            "window_title": session["window_title"],
            "start_time": session["start_time"],
            "end_time": session["end_time"],
            "duration_seconds": session["duration_seconds"]
        })

    return timeline
@router.get("/apps")
def app_statistics():

    sessions = get_all_sessions()

    apps = {}

    for session in sessions:

        app = session["friendly_name"]

        if app not in apps:
            apps[app] = {
                "application": app,
                "total_time_seconds": 0,
                "sessions": 0
            }

        apps[app]["total_time_seconds"] += session["duration_seconds"]
        apps[app]["sessions"] += 1

    result = list(apps.values())

    result.sort(
        key=lambda x: x["total_time_seconds"],
        reverse=True
    )

    for app in result:
        app["total_time_seconds"] = round(
            app["total_time_seconds"],
            2
        )

    return result
@router.get("/today")
def today_summary():

    sessions = get_all_sessions()

    total_time = 0
    coding_time = 0
    browser_time = 0

    coding_apps = {
        "Visual Studio Code",
        "Code.exe",
        "PyCharm",
        "PacketTracer.exe"
    }

    browser_apps = {
        "chrome.exe",
        "Google Chrome",
        "msedge.exe",
        "Microsoft Edge",
        "firefox.exe",
        "Firefox"
    }

    for session in sessions:

        duration = session["duration_seconds"]
        app = session["friendly_name"]

        total_time += duration

        if app in coding_apps:
            coding_time += duration

        elif app in browser_apps:
            browser_time += duration

    return {
        "total_sessions": len(sessions),
        "total_time_seconds": round(total_time, 2),
        "coding_time_seconds": round(coding_time, 2),
        "browser_time_seconds": round(browser_time, 2)
    }