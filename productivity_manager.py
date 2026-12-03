import json
import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

JSON_FILE = "tasks.json"
CSV_FILE = "tasks.csv"

PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]
CATEGORIES = ["Academic", "Personal", "Project"]


def load_tasks(filename=JSON_FILE):
    if not os.path.exists(filename):
        print(f"Note: '{filename}' not found. Starting with an empty task list.")
        return []

    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Error reading '{filename}': {e}. Starting with an empty task list.")
        return []

    if not isinstance(data, list):
        print(f"Error: '{filename}' does not contain a task list. Starting fresh.")
        return []

    valid_tasks = []
    skipped = 0
    for item in data:
        if not isinstance(item, dict):
            skipped += 1
            continue
        required_keys = ["id", "name", "category", "priority", "due_date", "status"]
        if not all(k in item and str(item[k]).strip() != "" for k in required_keys):
            skipped += 1
            continue
        if item["priority"] not in PRIORITIES or item["status"] not in STATUSES:
            skipped += 1
            continue
        try:
            datetime.strptime(str(item["due_date"]), "%Y-%m-%d")
        except ValueError:
            skipped += 1
            continue

        item.setdefault("description", "")
        item.setdefault("completed_date", None)
        valid_tasks.append(item)

    if skipped > 0:
        print(f"Warning: Skipped {skipped} invalid/corrupt record(s) from '{filename}'.")
    return valid_tasks


def save_tasks(tasks, json_filename=JSON_FILE, csv_filename=CSV_FILE):
    try:
        with open(json_filename, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4)

        df = pd.DataFrame(tasks)
        df.to_csv(csv_filename, index=False)
    except OSError as e:
        print(f"Error saving task files: {e}")


def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def get_valid_date(prompt="Enter due date (YYYY-MM-DD): "):
    while True:
        date_str = input(prompt).strip()
        try:
            parsed = datetime.strptime(date_str, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date! Please enter date in YYYY-MM-DD format (e.g., 2026-12-05).")


def get_valid_choice(prompt, valid_list):
    lower_map = {item.lower(): item for item in valid_list}
    while True:
        choice = input(prompt).strip().lower()
        if choice in lower_map:
            return lower_map[choice]
        print(f"Invalid choice! Please select from: {', '.join(valid_list)}")


def add_task(tasks):
    print("\n--- Add New Task ---")
    while True:
        name = input("Enter task name: ").strip()
        if name:
            break
        print("Task name cannot be empty.")

    description = input("Enter description (optional): ").strip()

    raw_cat = input("Enter category (Academic / Personal / Project or custom): ").strip()
    if not raw_cat:
        category = "Academic"
    else:
        matched = {c.lower(): c for c in CATEGORIES}
        category = matched.get(raw_cat.lower(), raw_cat.title())

    priority = get_valid_choice("Enter priority (High / Medium / Low): ", PRIORITIES)
    due_date = get_valid_date("Enter due date (YYYY-MM-DD): ")
    status = get_valid_choice("Enter status (Pending / In Progress / Completed): ", STATUSES)

    completed_date = None
    if status == "Completed":
        completed_date = get_valid_date("Enter completion date (YYYY-MM-DD): ")

    task = {
        "id": get_next_id(tasks),
        "name": name,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_date": completed_date,
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task #{task['id']} '{name}' added successfully!")


def display_task_list(task_list):
    if not task_list:
        print("\nNo matching tasks found.")
        return

    print("\nID | Task Name | Category | Priority | Due Date | Status | Completed Date")
    print("-" * 80)
    for t in task_list:
        comp = t.get("completed_date") or "-"
        print(f"{t['id']} | {t['name']} | {t['category']} | {t['priority']} | {t['due_date']} | {t['status']} | {comp}")
        if t.get("description"):
            print(f"     Description: {t['description']}")


def find_task_by_id(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def update_task(tasks):
    if not tasks:
        print("\nNo tasks available to update.")
        return

    display_task_list(tasks)
    raw_id = input("\nEnter Task ID to update: ").strip()
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID! Please enter a numeric Task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"\nUpdating Task #{task['id']} ('{task['name']}'). Press Enter to keep existing value.")

    new_name = input(f"New task name [{task['name']}]: ").strip()
    if new_name:
        task["name"] = new_name

    new_desc = input(f"New description [{task.get('description', '')}]: ").strip()
    if new_desc:
        task["description"] = new_desc

    new_cat = input(f"New category [{task['category']}]: ").strip()
    if new_cat:
        matched = {c.lower(): c for c in CATEGORIES}
        task["category"] = matched.get(new_cat.lower(), new_cat.title())

    new_prio = input(f"New priority (High/Medium/Low) [{task['priority']}]: ").strip()
    if new_prio:
        prio_map = {p.lower(): p for p in PRIORITIES}
        if new_prio.lower() in prio_map:
            task["priority"] = prio_map[new_prio.lower()]
        else:
            print("Invalid priority entered; keeping previous priority.")

    new_date = input(f"New due date (YYYY-MM-DD) [{task['due_date']}]: ").strip()
    if new_date:
        try:
            task["due_date"] = datetime.strptime(new_date, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format; keeping previous due date.")

    new_status = input(f"New status (Pending/In Progress/Completed) [{task['status']}]: ").strip()
    if new_status:
        status_map = {s.lower(): s for s in STATUSES}
        if new_status.lower() in status_map:
            task["status"] = status_map[new_status.lower()]
            if task["status"] == "Completed":
                if not task.get("completed_date"):
                    task["completed_date"] = get_valid_date("Enter completion date (YYYY-MM-DD): ")
            else:
                task["completed_date"] = None
        else:
            print("Invalid status entered; keeping previous status.")

    save_tasks(tasks)
    print("Task updated successfully!")


def delete_task(tasks):
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    display_task_list(tasks)
    raw_id = input("\nEnter Task ID to delete: ").strip()
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID! Please enter a numeric Task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if not task:
        print(f"Task with ID {task_id} not found.")
        return

    confirm = input(f"Are you sure you want to delete '{task['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print("Task deleted successfully!")
    else:
        print("Delete cancelled.")


def search_tasks(tasks):
    if not tasks:
        print("\nNo tasks in record.")
        return

    keyword = input("\nEnter keyword to search (name, description, or category): ").strip().lower()
    if not keyword:
        print("Please enter a search keyword.")
        return

    matches = [
        t for t in tasks
        if keyword in t["name"].lower()
        or keyword in str(t.get("description", "")).lower()
        or keyword in t["category"].lower()
    ]
    display_task_list(matches)


def view_productivity_report(tasks):
    if not tasks:
        print("\nNo tasks found to generate a productivity report.")
        return

    df = pd.DataFrame(tasks)
    total = len(df)
    completed = int((df["status"] == "Completed").sum())
    pending = int((df["status"] == "Pending").sum())
    in_progress = int((df["status"] == "In Progress").sum())
    completion_rate = round((completed / total) * 100)

    print("\n========= PRODUCTIVITY REPORT =========")
    print(f"Total Tasks         : {total}")
    print(f"Completed Tasks     : {completed}")
    print(f"Pending Tasks       : {pending}")
    print(f"In Progress         : {in_progress}")
    print(f"Completion Rate     : {completion_rate}%")

    print("\nCategory-wise Tasks:")
    cat_counts = df["category"].value_counts()
    for cat, count in cat_counts.items():
        print(f"{cat:<20}: {int(count)}")

    print("\nCompleted Tasks by Category:")
    comp_df = df[df["status"] == "Completed"]
    if not comp_df.empty:
        comp_cat_counts = comp_df["category"].value_counts()
        for cat, count in comp_cat_counts.items():
            print(f"{cat:<20}: {int(count)}")
    else:
        print("No completed tasks yet.")

    print("\nPriority Distribution:")
    for prio in PRIORITIES:
        count = int((df["priority"] == prio).sum())
        print(f"{prio:<20}: {count}")

    print("========================================")


def generate_charts(tasks):
    if not tasks:
        print("\nNo tasks available to generate charts.")
        return

    df = pd.DataFrame(tasks)

    # 1. Pie chart: Completed vs Pending tasks
    comp_vs_pend = df[df["status"].isin(["Completed", "Pending"])]["status"].value_counts()
    if not comp_vs_pend.empty:
        plt.figure(figsize=(6, 6))
        plt.pie(comp_vs_pend.values, labels=comp_vs_pend.index, autopct="%1.1f%%", startangle=90)
        plt.title("Completed vs Pending Tasks")
        plt.tight_layout()
        plt.savefig("completed_vs_pending.png")
        plt.close()

    # 2. Bar chart: Tasks in different categories
    cat_counts = df["category"].value_counts()
    plt.figure(figsize=(7, 4))
    plt.bar(cat_counts.index, cat_counts.values)
    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig("tasks_by_category.png")
    plt.close()

    # 3. Bar chart: High, Medium, Low priority tasks
    prio_counts = [int((df["priority"] == p).sum()) for p in PRIORITIES]
    plt.figure(figsize=(6, 4))
    plt.bar(PRIORITIES, prio_counts)
    plt.title("Tasks by Priority")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig("tasks_by_priority.png")
    plt.close()

    # 4. Line chart: Task completion over time (if completion dates are recorded)
    completed_tasks = df[df["status"] == "Completed"].copy()
    completed_tasks = completed_tasks[completed_tasks["completed_date"].notna() & (completed_tasks["completed_date"] != "")]
    if not completed_tasks.empty:
        daily_completed = completed_tasks.groupby("completed_date")["id"].count().sort_index()
        plt.figure(figsize=(7, 4))
        plt.plot(daily_completed.index, daily_completed.values, marker="o")
        plt.title("Task Completion Over Time")
        plt.xlabel("Completion Date")
        plt.ylabel("Completed Tasks")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig("completion_over_time.png")
        plt.close()
        print("Charts saved: completed_vs_pending.png, tasks_by_category.png, tasks_by_priority.png, completion_over_time.png")
    else:
        print("Charts saved: completed_vs_pending.png, tasks_by_category.png, tasks_by_priority.png")
        print("(Note: Line chart skipped because no completion dates were recorded yet.)")


def show_menu():
    print("\n====================================")
    print("    PRODUCTIVITY MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Productivity Report")
    print("7. Generate Charts")
    print("8. Exit")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            display_task_list(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            view_productivity_report(tasks)
        elif choice == "7":
            generate_charts(tasks)
        elif choice == "8":
            save_tasks(tasks)
            print("Tasks saved. Exiting Productivity Management System. Goodbye!")
            break
        else:
            print("Invalid menu choice! Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()