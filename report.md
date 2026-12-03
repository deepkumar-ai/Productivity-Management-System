# Project Report: Productivity Management System Using Python

**Student Name:** Deep Kumar
**Course:** BCA (AI & Data Science) — Semester 1  
**Project Type:** Python Task & Productivity Tracking Application  

---

## 1. Objective & Problem Statement

Students frequently juggle overlapping academic assignments, project milestones, and personal commitments across multiple deadlines. Without structured tracking, it is difficult to prioritize urgent work or measure actual completion progress. The objective of this project is to build a single, self-contained Python application that enables users to record, update, search, and delete tasks while analyzing completion trends through Pandas statistics and Matplotlib charts.

---

## 2. Phase-Wise System Design & Implementation

### Phase 1: Planning & Data Design
Each task is modeled as a Python dictionary stored inside a list and persisted to `tasks.json` and `tasks.csv`. The schema captures:
- `id`: Auto-incremented integer identifier
- `name`: Task title
- `description`: Optional notes describing the task
- `category`: `Academic`, `Personal`, `Project`, or custom category
- `priority`: `High`, `Medium`, or `Low`
- `due_date`: Target deadline in `YYYY-MM-DD` format
- `status`: `Pending`, `In Progress`, or `Completed`
- `completed_date`: Date recorded (`YYYY-MM-DD`) when status is `Completed`

### Phase 2: Core Functionality & File Storage
The application (`productivity_manager.py`) is organized into modular user-defined functions:
- `load_tasks()` and `save_tasks()` read and write records in both JSON (`tasks.json`) and CSV (`tasks.csv`) formats so data persists across sessions.
- `add_task()`, `display_task_list()`, `update_task()`, `delete_task()`, and `search_tasks()` implement full CRUD and keyword filtering workflows through an interactive loop (`1–8`).

### Phase 3: Productivity Analysis & Visualization
Using **Pandas**, `view_productivity_report()` converts stored task dictionaries into a DataFrame to compute:
- Total tasks, completed count, pending count, and in-progress count
- Overall completion rate percentage
- Category-wise task counts and completed task counts per category
- Priority distribution across `High`, `Medium`, and `Low`

Using **Matplotlib**, `generate_charts()` produces four labeled visualizations:
1. **Completed vs Pending Tasks (`completed_vs_pending.png`):** Pie chart comparing finished and pending tasks.
2. **Tasks by Category (`tasks_by_category.png`):** Bar chart showing workload across categories.
3. **Tasks by Priority (`tasks_by_priority.png`):** Bar chart comparing `High`, `Medium`, and `Low` priority tasks.
4. **Task Completion Over Time (`completion_over_time.png`):** Line chart plotting completed tasks by completion date.

### Phase 4: Testing & Exception Handling
Defensive validation and `try-except` blocks ensure the program never crashes on unexpected user input or file issues:
- **Invalid Date Input:** Enforces strict `YYYY-MM-DD` parsing via `datetime.strptime()` and re-prompts on invalid dates.
- **Invalid Priority / Status:** Validates against allowed options (`High`/`Medium`/`Low` and `Pending`/`In Progress`/`Completed`) case-insensitively.
- **Invalid Menu Choice / Task ID:** Handles out-of-range menu numbers, non-numeric IDs, and non-existent task IDs with clear error messages.
- **Missing or Corrupt Files:** Safely initializes an empty task list if `tasks.json` does not exist and skips malformed records without crashing.

---

## 3. Sample Execution Results & Analysis

Using a sample student dataset of 5 active tasks across `Project` (3 tasks) and `Academic` (2 tasks):
- **Total Tasks:** 5
- **Completed Tasks:** 2 (`capstone data handling`, `capstone web dev`)
- **In Progress Tasks:** 2 (`presentation in communication skills class`, `maths worksheet solve`)
- **Pending Tasks:** 1 (`capstone submission python`)
- **Completion Rate:** 40%
- **Priority Breakdown:** 4 High-priority tasks, 1 Medium-priority task, and 0 Low-priority tasks.

**Key Insight:** High-priority capstone deliverables accounted for 80% of the workload, with 66.7% of `Project` tasks completed on schedule while `Academic` tasks remained in progress—highlighting the need to allocate dedicated study blocks for coursework alongside project work.

---

## 4. Conclusion & Future Enhancements

The Productivity Management System fulfills all five project phases within a single unified Python script. It demonstrates practical use of Python data structures, file handling, exception handling, Pandas data aggregation, and Matplotlib charting. Future enhancements could include automated deadline reminders, recurring task scheduling, and an interactive web dashboard.