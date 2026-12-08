
import sys
from pathlib import Path
from datetime import date

import streamlit as st

# Add project root to Python path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.database.db_manager import initialize_database
from app.services.task_service import (
    add_task, get_all_tasks, complete_task
)
from app.services.activity_service import (
    record_activity, get_recent_activity
)
from app.agents.priority_agent import analyze_priorities
from app.agents.study_agent import StudyPlannerAgent
from app.agents.insight_agent import InsightAgent


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="LIFEWISE | AI Life Manager",
    page_icon="🌱",
    layout="wide"
)

initialize_database()


# ---------------- HEADER ----------------

st.title("🌱 LIFEWISE")
st.subheader("Your Personal Intelligent Life Management System")

st.caption(
    "One platform to organize tasks, plan studies, "
    "analyze workload and monitor agent activities."
)

st.divider()


# ---------------- DASHBOARD METRICS ----------------

tasks = get_all_tasks()

total = len(tasks)
completed = sum(t["status"] == "completed" for t in tasks)
pending = sum(t["status"] == "pending" for t in tasks)

completion_rate = (
    round(completed / total * 100, 1) if total else 0
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Tasks", total)
c2.metric("Completed", completed)
c3.metric("Pending", pending)
c4.metric("Completion Rate", f"{completion_rate}%")

st.progress(completion_rate / 100)

st.divider()


# ---------------- NAVIGATION TABS ----------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Task Manager",
    "📚 Study Planner",
    "🧠 AI Insights",
    "📊 Agent Activity"
])


# ---------------- TASK MANAGER ----------------

with tab1:
    st.header("Task Management")

    with st.form("add_task_form"):
        title = st.text_input("Task title")
        deadline = st.date_input(
            "Deadline",
            value=date.today()
        )

        submitted = st.form_submit_button("➕ Add Task")

        if submitted:
            result = add_task(title, deadline.isoformat())

            if result["success"]:
                record_activity(
                    "Task Agent",
                    "Create task",
                    result["message"]
                )
                st.success(result["message"])
                st.rerun()
            else:
                st.error(result["message"])

    st.subheader("Your Tasks")

    tasks = analyze_priorities()

    if tasks:
        for task in tasks:
            with st.container(border=True):
                col1, col2, col3 = st.columns([4, 2, 1])

                with col1:
                    st.write(f"**{task['title']}**")
                    st.caption(
                        f"Deadline: {task['deadline']} | "
                        f"Status: {task['status'].title()}"
                    )

                with col2:
                    st.write(f"Priority: **{task['priority']}**")

                with col3:
                    if task["status"] == "pending":
                        if st.button(
                            "Complete",
                            key=f"complete_{task['id']}"
                        ):
                            result = complete_task(task["id"])

                            if result["success"]:
                                record_activity(
                                    "Task Agent",
                                    "Complete task",
                                    result["message"]
                                )
                                st.success(result["message"])
                                st.rerun()
    else:
        st.info("No tasks yet. Add your first task above.")


# ---------------- STUDY PLANNER ----------------

with tab2:
    st.header("Personal Study Planner")

    with st.form("study_form"):
        subject = st.text_input("Subject name")

        exam_date = st.date_input(
            "Exam date",
            value=date.today()
        )

        hours = st.number_input(
            "Study hours per day",
            min_value=0.5,
            max_value=16.0,
            value=2.0,
            step=0.5
        )

        study_submit = st.form_submit_button(
            "Generate Study Plan"
        )

    if study_submit:
        result = StudyPlannerAgent().create_study_plan(
            subject,
            exam_date.isoformat(),
            hours
        )

        if result["success"]:
            record_activity(
                "Study Planner Agent",
                "Create study plan",
                f"Created study plan for {subject}"
            )

            st.session_state["study_plan"] = result
        else:
            st.error(result["message"])

    plan = st.session_state.get("study_plan")

    if plan:
        st.success(
            f"Study plan created for {plan['subject']}"
        )

        st.metric("Study Days", plan["total_study_days"])

        for item in plan["daily_plan"]:
            with st.container(border=True):
                st.write(f"**{item['date']}**")
                st.write(item["focus"])
                st.caption(
                    f"Study duration: {item['study_hours']} hours"
                )


# ---------------- INSIGHTS ----------------

with tab3:
    st.header("Workload Intelligence")

    if st.button("Analyze My Workload"):
        result = InsightAgent().generate_insights()

        record_activity(
            "Insight Agent",
            "Generate insights",
            "Analyzed workload from dashboard"
        )

        st.session_state["insights"] = result

    insights = st.session_state.get("insights")

    if insights:
        summary = insights["summary"]

        a, b, c = st.columns(3)

        a.metric("Total Tasks", summary["total_tasks"])
        b.metric("Pending", summary["pending_tasks"])
        c.metric("Completed", summary["completed_tasks"])

        st.subheader("Priority Breakdown")
        st.json(summary["priority_breakdown"])

        st.subheader("Recommendations")

        for recommendation in insights["recommendations"]:
            st.info("💡 " + recommendation)

    else:
        st.info("Click Analyze My Workload to generate insights.")


# ---------------- AGENT ACTIVITY ----------------

with tab4:
    st.header("Agent Monitoring Center")

    if st.button("Refresh Activity"):
        st.rerun()

    activities = get_recent_activity(50)

    if activities:
        st.dataframe(
            activities,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No agent activities recorded yet.")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "LIFEWISE | Local execution mode | "
    "Python + Streamlit + SQLite"
)

st.caption(
    "Current agents: Task Agent | Priority Agent | "
    "Study Planner Agent | Insight Agent"
)
