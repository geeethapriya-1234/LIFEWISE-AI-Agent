
from app.database.db_manager import get_connection


def record_activity(agent_name, action, details=""):
    """Record an agent's activity in SQLite."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO activity_logs (agent_name, action, details)
            VALUES (?, ?, ?)
            """,
            (agent_name, action, details)
        )

    return {
        "success": True,
        "activity_id": cursor.lastrowid,
        "message": "Activity recorded successfully."
    }


def get_recent_activity(limit=20):
    """Retrieve the latest agent activities."""

    limit = max(1, min(int(limit), 100))

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT * FROM activity_logs
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [dict(row) for row in rows]


if __name__ == "__main__":
    print(record_activity(
        "Task Agent",
        "Task created",
        "Created Complete project documentation"
    ))

    print(get_recent_activity())
