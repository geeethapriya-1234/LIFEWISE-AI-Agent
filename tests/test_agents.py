
import unittest
from datetime import date, timedelta
from unittest.mock import patch
from app.services.task_service import add_task

from app.agents.study_agent import StudyPlannerAgent
from app.agents.insight_agent import InsightAgent


class TestStudyPlannerAgent(unittest.TestCase):

    def setUp(self):
        self.agent = StudyPlannerAgent()

    def test_valid_study_plan(self):
        exam_date = (date.today() + timedelta(days=3)).isoformat()

        result = self.agent.create_study_plan(
            "Python", exam_date, 2
        )

        self.assertTrue(result["success"])
        self.assertEqual(result["subject"], "Python")
        self.assertGreater(len(result["daily_plan"]), 0)

    def test_empty_subject(self):
        result = self.agent.create_study_plan(
            "", "2026-12-20", 2
        )

        self.assertFalse(result["success"])

    def test_invalid_hours(self):
        result = self.agent.create_study_plan(
            "Python", "2026-12-20", 0
        )

        self.assertFalse(result["success"])


class TestInsightAgent(unittest.TestCase):

    @patch("app.agents.insight_agent.get_all_tasks")
    @patch("app.agents.insight_agent.analyze_priorities")
    def test_workload_insights(self, mock_priorities, mock_tasks):

        mock_tasks.return_value = [
            {"id": 1, "status": "completed"},
            {"id": 2, "status": "pending"}
        ]

        mock_priorities.return_value = [
            {"id": 1, "status": "completed", "priority": "Completed"},
            {"id": 2, "status": "pending", "priority": "High"}
        ]

        result = InsightAgent().generate_insights()

        self.assertTrue(result["success"])
        self.assertEqual(result["summary"]["total_tasks"], 2)
        self.assertEqual(result["summary"]["pending_tasks"], 1)
        self.assertEqual(result["summary"]["completion_rate"], 50.0)


if __name__ == "__main__":
    unittest.main()
class TestTaskValidation(unittest.TestCase):

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            add_task("Test task", "2026-15-45")

    def test_invalid_date_format(self):
        with self.assertRaises(ValueError):
            add_task("Test task", "15-12-2026")