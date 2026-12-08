
from datetime import date, datetime, timedelta


class StudyPlannerAgent:

    def create_study_plan(self, subject, exam_date, hours_per_day):

        if not subject.strip():
            return {"success": False, "message": "Subject is required."}

        try:
            exam_day = datetime.strptime(
                exam_date, "%Y-%m-%d"
            ).date()
        except ValueError:
            return {
                "success": False,
                "message": "Use exam date format YYYY-MM-DD."
            }

        if exam_day < date.today():
            return {
                "success": False,
                "message": "Exam date cannot be in the past."
            }

        try:
            hours = float(hours_per_day)
            if not 0 < hours <= 16:
                raise ValueError
        except (ValueError, TypeError):
            return {
                "success": False,
                "message": "Study hours must be greater than 0 and at most 16."
            }

        days = max(1, (exam_day - date.today()).days)

        plan = []

        for day in range(days):
            study_date = date.today() + timedelta(days=day)

            if day == days - 1:
                focus = "Final revision and practice test"
            elif day % 2 == 0:
                focus = "Understand concepts and make notes"
            else:
                focus = "Solve questions and practice problems"

            plan.append({
                "date": study_date.isoformat(),
                "subject": subject.strip(),
                "focus": focus,
                "study_hours": hours
            })

        return {
            "success": True,
            "agent": "Study Planner Agent",
            "subject": subject,
            "exam_date": exam_date,
            "total_study_days": len(plan),
            "daily_plan": plan
        }


if __name__ == "__main__":
    agent = StudyPlannerAgent()

    result = agent.create_study_plan(
        "Java Programming",
        "2026-12-10",
        3
    )

    print(result)
