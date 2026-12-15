"""Saves and loads the to-do list from a JSON file."""
import json
import os

DATA_FILE = "tasks.json"


def load_tasks(path=DATA_FILE):
    if not os.path.exists(path):
        return []
    try:
        with open(path) as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"{path} is corrupted; fix or remove it: {e}")


def save_tasks(tasks, path=DATA_FILE):
    tmp_path = path + ".tmp"
    with open(tmp_path, "w") as f:
        json.dump(tasks, f)
    os.replace(tmp_path, path)


def delete_file(name):
    if os.path.basename(name) != name or name in ("", ".", ".."):
        raise ValueError("Invalid file name")
    os.remove(os.path.join("data", name))
