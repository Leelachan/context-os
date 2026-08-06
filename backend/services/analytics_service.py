from collections import defaultdict


def generate_analytics(sessions):
    total_time = 0
    app_usage = defaultdict(float)

    for session in sessions:
        duration = session["duration_seconds"]
        application = session["application"]

        total_time += duration
        app_usage[application] += duration

    top_apps = sorted(
        app_usage.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return {
        "total_sessions": len(sessions),
        "total_time_seconds": round(total_time, 2),
        "most_used_application": top_apps[0][0] if top_apps else None,
        "top_5_applications": [
            {
                "application": app,
                "time_seconds": round(seconds, 2)
            }
            for app, seconds in top_apps[:5]
        ]
    }