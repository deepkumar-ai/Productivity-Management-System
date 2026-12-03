# Productivity Management System

A single-application, menu-driven Python project built to manage daily tasks, track deadlines and priorities, store records persistently in JSON and CSV formats, analyze productivity metrics using Pandas, and generate visual charts using Matplotlib.

---

## Features

1. **Add New Task:** Records task name, optional description, category (`Academic`, `Personal`, `Project`, or custom), priority (`High`, `Medium`, `Low`), due date (`YYYY-MM-DD`), status (`Pending`, `In Progress`, `Completed`), and completion date.
2. **View All Tasks:** Displays all stored tasks in a clean tabular layout.
3. **Update Task:** Modifies existing task details, priority, due date, or status while automatically managing completion dates.
4. **Delete Task:** Removes unwanted tasks with a confirmation prompt.
5. **Search Task:** Filters tasks by keyword across task name, description, and category.
6. **View Productivity Report:** Calculates total tasks, completed/pending/in-progress counts, overall completion percentage, category-wise breakdowns, and priority distribution using Pandas.
7. **Generate Charts:** Exports Matplotlib visualizations:
   - `completed_vs_pending.png` (Pie chart)
   - `tasks_by_category.png` (Bar chart)
   - `tasks_by_priority.png` (Bar chart)
   - `completion_over_time.png` (Line chart)
8. **Persistent Storage & Error Handling:** Automatically saves records to `tasks.json` and `tasks.csv` and handles invalid dates, invalid priorities/statuses, invalid menu options, missing files, and malformed records gracefully.

---

## Project Structure

```text
productivity-management-system/
├── productivity_manager.py       # Main single-file Python application
├── tasks.json                    # Persistent JSON task database
├── tasks.csv                     # Exported CSV task records
├── completed_vs_pending.png      # Pie chart: Completed vs Pending tasks
├── tasks_by_category.png         # Bar chart: Task distribution by category
├── tasks_by_priority.png         # Bar chart: Task distribution by priority
├── completion_over_time.png      # Line chart: Completed tasks over time
├── README.md                     # Setup and execution guide
├── report.md                     # Project report covering Phases 1–5
└── screenshots/                  # Terminal & chart output screenshots# Productivity-Management-System
