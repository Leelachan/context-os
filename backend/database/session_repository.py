from database.connection import get_connection


def save_session(session):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO sessions (
        application,
        friendly_name,
        window_title,
        start_time,
        end_time,
        duration_seconds
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            session["application"],
            session.get("friendly_name", session["application"]),
            session["window_title"],
            session["start_time"],
            session["end_time"],
            session["duration_seconds"],
        ),
    )

    connection.commit()

    cursor.close()
    connection.close()


def get_all_sessions():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            application,
            friendly_name,
            window_title,
            start_time,
            end_time,
            duration_seconds
        FROM sessions
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    sessions = []

    for row in rows:
        sessions.append({
            "id": row[0],
            "application": row[1],
            "friendly_name": row[2],
            "window_title": row[3],
            "start_time": str(row[4]),
            "end_time": str(row[5]),
            "duration_seconds": row[6]
        })

    cursor.close()
    connection.close()

    return sessions
def get_latest_session():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            application,
            friendly_name,
            window_title,
            start_time,
            end_time,
            duration_seconds
        FROM sessions
        ORDER BY id DESC
        LIMIT 1
    """)

    row = cursor.fetchone()

    cursor.close()
    connection.close()

    if row is None:
        return {"message": "No sessions found."}

    return {
        "id": row[0],
        "application": row[1],
        "friendly_name": row[2],
        "window_title": row[3],
        "start_time": str(row[4]),
        "end_time": str(row[5]),
        "duration_seconds": row[6]
    }

def get_session_by_id(session_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            application,
            friendly_name,
            window_title,
            start_time,
            end_time,
            duration_seconds
        FROM sessions
        WHERE id = %s
    """, (session_id,))

    row = cursor.fetchone()

    cursor.close()
    connection.close()

    if row is None:
        return {"message": "Session not found."}

    return {
        "id": row[0],
        "application": row[1],
        "friendly_name": row[2],
        "window_title": row[3],
        "start_time": str(row[4]),
        "end_time": str(row[5]),
        "duration_seconds": row[6]
    }