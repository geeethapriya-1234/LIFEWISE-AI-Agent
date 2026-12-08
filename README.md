# LIFEWISE – Intelligent Personal Management System

LIFEWISE is a modular personal management platform designed to help users organize daily tasks, plan their studies, monitor workload, and track productivity.

## Features

- **Task Manager:** Create, view, and complete tasks.
- **Priority Agent:** Classify tasks based on deadlines.
- **Study Planner:** Generate structured study schedules.
- **Insight Agent:** Analyze task completion and workload.
- **Activity Tracking:** Maintain a history of agent activities.
- **Interactive Dashboard:** Access all features through Streamlit.
- **SQLite Database:** Store tasks and activity logs locally.
- **Automated Testing:** Validate core functionality.

## Technology Stack

- Python
- Streamlit
- SQLite
- Unittest

## Project Architecture

- `app/agents/` – Specialist agents
- `app/database/` – Database management
- `app/services/` – Application services
- `tests/` – Automated tests
- `data/` – Local database and data files

## Installation

```bash
python -m pip install streamlit
```

## Run the Application

```bash
python -m streamlit run app/dashboard.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Execution Mode

LIFEWISE currently runs locally using Python-based rule-driven agents. It does not require paid API credits or an external AI service.

## Project Goal

To demonstrate modular agent orchestration, task automation, data management, workload analysis, and an interactive user experience.
