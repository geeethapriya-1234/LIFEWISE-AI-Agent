
import json
from pathlib import Path

TASK_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def load_tasks():
    if TASK_FILE.exists():
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    TASK_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(title, deadline):
    tasks = load_tasks()

    task = {
        "id": len(tasks) + 1,
        "title": title,
        "deadline": deadline,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks(tasks)

    return task


def list_tasks():
    return load_tasks()


def complete_task(task_id):
    tasks = load_tasks()


from datetime import date

def prioritize_tasks():
    tasks = load_tasks()
    today = date.today()

    for task in tasks:
        if task["status"] == "completed":
            task["priority"] = "Completed"
            continue

        deadline = date.fromisoformat(task["deadline"])
        days_left = (deadline - today).days

        if days_left < 0:
            task["priority"] = "Overdue"
        elif days_left <= 2:
            task["priority"] = "High"
        elif days_left <= 5:
            task["priority"] = "Medium"
        else:
            task["priority"] = "Low"

    tasks.sort(
        key=lambda task: (
            task["status"] == "completed",
            task["deadline"]
        )
    )

    save_tasks(tasks)
    return tasks


    

if __name__ == "__main__":
    print("PRIORITIZED TASKS:")
    for task in prioritize_tasks():
        print(task)