"""A small command-line to-do list app."""
from utils import parse_due_date, is_overdue, percent_done
from storage import load_tasks, save_tasks


def add_task(title, due_text, tasks=None):
    if tasks is None:
        tasks = []
    task = {"id": max((t["id"] for t in tasks), default=-1) + 1, "title": title, "due": due_text, "done": False}
    tasks.append(task)
    return tasks


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
    return tasks


def remove_task(tasks, task_id):
    tasks[:] = [task for task in tasks if task["id"] != task_id]
    return tasks


def overdue_tasks(tasks, today):
    return [t for t in tasks if is_overdue(parse_due_date(t["due"]), today)]


def summary(tasks):
    return f"{len(tasks)} tasks, {percent_done(tasks)}% done"


if __name__ == "__main__":
    tasks = load_tasks()
    command = input("Command (add/done/list): ")
    if command == "add":
        title = input("Title: ")
        due_text = input("Due (YYYY-MM-DD): ")
        parse_due_date(due_text)  # raises ValueError now, before bad data is saved
        tasks = add_task(title, due_text, tasks)
    elif command == "done":
        tasks = complete_task(tasks, int(input("Task id: ")))
    print(summary(tasks))
    save_tasks(tasks)
