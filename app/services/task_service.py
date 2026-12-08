
from app.database.db_manager import get_connection
from datetime import datetime


def add_task(title, deadline):
    """Add a new task to the database."""

    if not title or not title.strip():
        return {"success": False, "message": "Task title cannot be empty."}

    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Deadline must be a valid date in YYYY-MM-DD format")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, deadline)
            VALUES (?, ?)
            """,
            (title.strip(), deadline)
        )

        task_id = cursor.lastrowid

    return {
        "success": True,
        "task_id": task_id,
        "message": f"Task '{title}' added successfully."
    }


def get_all_tasks():
    """Retrieve all tasks."""

    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM tasks ORDER BY deadline ASC"
        ).fetchall()

    return [dict(row) for row in rows]


def complete_task(task_id):
    """Mark a task as completed."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET status = 'completed'
            WHERE id = ? AND status != 'completed'
            """,
            (task_id,)
        )

    if cursor.rowcount == 0:
        return {"success": False, "message": "Task not found or already completed."}

    return {"success": True, "message": f"Task {task_id} completed successfully."}
