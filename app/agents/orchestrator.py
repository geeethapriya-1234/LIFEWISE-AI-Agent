
from app.services.task_service import (
    add_task,
    get_all_tasks,
    complete_task
)
from app.services.activity_service import (
    record_activity,
    get_recent_activity
)
from app.agents.priority_agent import analyze_priorities
from app.agents.study_agent import StudyPlannerAgent
from app.agents.insight_agent import InsightAgent


class LifeWiseOrchestrator:
    """Central coordinator for LIFEWISE specialist agents."""

    def log(self, agent, action, details=""):
        record_activity(agent, action, details)

    def create_study_plan(self, subject, exam_date, hours):
        agent = StudyPlannerAgent()
        result = agent.create_study_plan(
            subject, exam_date, hours
        )

        if result["success"]:
            self.log(
                "Study Planner Agent",
                "Create study plan",
                f"Created study plan for {subject}"
            )

        return result

    def generate_insights(self):
        agent = InsightAgent()
        result = agent.generate_insights()

        if result["success"]:
            self.log(
                "Insight Agent",
                "Generate insights",
                "Analyzed workload and generated recommendations"
            )

        return result

    def process_request(self, request):

        if not request or not request.strip():
            return {
                "success": False,
                "agent": "Orchestrator",
                "message": "Please enter a request."
            }

        request = request.strip()
        command = request.lower()

        try:
            if command == "list tasks":
                result = get_all_tasks()
                self.log("Task Agent", "List tasks", "Retrieved task list")

                return {
                    "success": True,
                    "agent": "Task Agent",
                    "data": result
                }

            elif command == "priorities":
                result = analyze_priorities()
                self.log(
                    "Priority Agent",
                    "Analyze priorities",
                    "Analyzed task deadlines"
                )

                return {
                    "success": True,
                    "agent": "Priority Agent",
                    "data": result
                }

            elif command == "insights":
                return self.generate_insights()

            elif command == "activity":
                return {
                    "success": True,
                    "agent": "Activity Monitor",
                    "data": get_recent_activity()
                }

            elif command.startswith("add task |"):
                parts = request.split("|", 2)

                if len(parts) != 3:
                    raise ValueError(
                        "Use: add task | title | YYYY-MM-DD"
                    )

                result = add_task(
                    parts[1].strip(),
                    parts[2].strip()
                )

                if result["success"]:
                    self.log(
                        "Task Agent",
                        "Create task",
                        result["message"]
                    )

                return {**result, "agent": "Task Agent"}

            elif command.startswith("complete task |"):
                parts = request.split("|", 1)

                if len(parts) != 2:
                    raise ValueError(
                        "Use: complete task | ID"
                    )

                result = complete_task(int(parts[1].strip()))

                if result["success"]:
                    self.log(
                        "Task Agent",
                        "Complete task",
                        result["message"]
                    )

                return {**result, "agent": "Task Agent"}

            elif command.startswith("study plan |"):
                parts = request.split("|")

                if len(parts) != 4:
                    raise ValueError(
                        "Use: study plan | subject | YYYY-MM-DD | hours"
                    )

                return self.create_study_plan(
                    parts[1].strip(),
                    parts[2].strip(),
                    parts[3].strip()
                )

            return {
                "success": False,
                "agent": "Orchestrator",
                "message": (
                    "Unknown command. Try: list tasks, priorities, "
                    "insights, activity, add task | title | YYYY-MM-DD, "
                    "complete task | ID, or study plan | subject | "
                    "YYYY-MM-DD | hours."
                )
            }

        except (ValueError, TypeError) as error:
            return {
                "success": False,
                "agent": "Orchestrator",
                "message": str(error)
            }


if __name__ == "__main__":
    agent = LifeWiseOrchestrator()

    print("LIFEWISE Multi-Agent System")
    print("Commands: list tasks | priorities | insights | activity | exit")

    while True:
        request = input("\nYou: ")

        if request.strip().lower() == "exit":
            print("LIFEWISE: Goodbye!")
            break

        print("\nLIFEWISE:", agent.process_request(request))
