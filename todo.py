"""Command-line to-do list manager (UCS745 Lab - Q1)."""
import argparse
import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, title, priority="medium", due=None):
    if priority not in ("low", "medium", "high"):
        raise ValueError("priority must be low, medium or high")
    task = {"title": title, "done": False, "priority": priority, "due": due}
    tasks.append(task)
    return task


def complete_task(tasks, number):
    tasks[number - 1]["done"] = True


def format_task(number, task):
    mark = "x" if task["done"] else " "
    due = f" - due {task['due']}" if task.get("due") else ""
    return f"{number}. [{mark}] {task['title']} ({task.get('priority', 'medium')}){due}"


def main():
    parser = argparse.ArgumentParser(description="Simple to-do list")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add")
    add.add_argument("title")
    add.add_argument("--priority", default="medium")
    add.add_argument("--due", help="due date, e.g. 2026-12-05")
    done = sub.add_parser("done")
    done.add_argument("number", type=int)
    sub.add_parser("list")
    args = parser.parse_args()

    tasks = load_tasks()
    if args.command == "add":
        add_task(tasks, args.title, args.priority, args.due)
    elif args.command == "done":
        complete_task(tasks, args.number)
    for i, task in enumerate(tasks, 1):
        print(format_task(i, task))
    save_tasks(tasks)


if __name__ == "__main__":
    main()
