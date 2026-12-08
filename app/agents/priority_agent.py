
from datetime import date, datetime
from app.services.task_service import get_all_tasks


def analyze_priorities():
    """Analyze pending tasks and assign priority levels."""

    tasks = get_all_tasks()
    today = date.today()

    analyzed_tasks = []

    for task in tasks:
        if task["status"] == "completed":
            priority = "Completed"
            days_left = None

        else:
            try:
                deadline = datetime.strptime(
                    task["deadline"], "%Y-%m-%d"
                ).date()
            except ValueError:
                priority = "Invalid deadline"
                days_left = None
            else:
                days_left = (deadline - today).days

                if days_left < 0:
                    priority = "Overdue"
                elif days_left <= 2:
                    priority = "High"
                elif days_left <= 5:
                    priority = "Medium"
                else:
                    priority = "Low"

        analyzed_tasks.append({
            "id": task["id"],
            "title": task["title"],
            "deadline": task["deadline"],
            "status": task["status"],
            "days_left": days_left,
            "priority": priority
        })

    return sorted(
        analyzed_tasks,
        key=lambda task: (
            task["status"] == "completed",
            {"Overdue": 0, "High": 1, "Medium": 2, "Low": 3}.get(
                task["priority"], 4
            ),
            task["days_left"] if task["days_left"] is not None else 0
        )
    )


if __name__ == "__main__":
    for task in analyze_priorities():
        print(task)
