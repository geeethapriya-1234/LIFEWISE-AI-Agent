
# LIFEWISE – System Architecture

## Architecture Overview

```mermaid
flowchart TD
    U[User] --> D[Streamlit Dashboard]

    D --> O[Agent Orchestrator]

    O --> T[Task Service]
    O --> S[Study Planner Agent]
    O --> P[Priority Agent]
    O --> I[Insight Agent]

    T --> DB[(SQLite Database)]
    S --> DB
    P --> DB
    I --> DB

    O --> A[Activity Service]
    A --> DB

    D --> R[Results and Insights]
    O --> R
    R --> U
```

## Main Components

1. **Dashboard:** User interface built with Streamlit.
2. **Orchestrator:** Routes supported requests to the appropriate specialist component.
3. **Task Service:** Creates, retrieves, and completes tasks.
4. **Study Planner Agent:** Generates study schedules.
5. **Priority Agent:** Calculates task priorities based on deadlines.
6. **Insight Agent:** Analyzes workload and completion statistics.
7. **Activity Service:** Records agent actions.
8. **SQLite:** Stores tasks and activity logs.

## Execution Flow

User Request → Dashboard → Orchestrator → Specialist Component → Database → Result.
