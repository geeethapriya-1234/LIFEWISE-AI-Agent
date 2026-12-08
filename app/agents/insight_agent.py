
from collections import Counter

from app.services.task_service import get_all_tasks
from app.agents.priority_agent import analyze_priorities


class InsightAgent:

    def generate_insights(self):
        tasks = get_all_tasks()
        priorities = analyze_priorities()

        pending = [
            task for task in tasks
            if task["status"] == "pending"
        ]

        completed = [
            task for task in tasks
            if task["status"] == "completed"
        ]

        priority_counts = Counter(
            task["priority"] for task in priorities
            if task["status"] == "pending"
        )

        total = len(tasks)
        completion_rate = (
            round(len(completed) / total * 100, 1)
            if total else 0
        )

        recommendations = []

        if not tasks:
            recommendations.append(
                "Start by adding your tasks and deadlines."
            )

        if priority_counts["Overdue"]:
            recommendations.append(
                f"You have {priority_counts['Overdue']} overdue task(s). "
                "Review and reschedule them."
            )

        if priority_counts["High"]:
            recommendations.append(
                f"You have {priority_counts['High']} high-priority task(s). "
                "Focus on these first."
            )

        if len(pending) >= 5:
            recommendations.append(
                "Your pending workload is large. Break tasks into smaller steps."
            )

        if not recommendations and pending:
            recommendations.append(
                "Your workload looks manageable. Continue following your plan."
            )

        if not pending and tasks:
            recommendations.append(
                "All tasks are completed. Add your next goals."
            )

        return {
            "success": True,
            "agent": "Insight Agent",
            "summary": {
                "total_tasks": total,
                "pending_tasks": len(pending),
                "completed_tasks": len(completed),
                "completion_rate": completion_rate,
                "priority_breakdown": dict(priority_counts)
            },
            "recommendations": recommendations
        }


if __name__ == "__main__":
    agent = InsightAgent()
    print(agent.generate_insights())
