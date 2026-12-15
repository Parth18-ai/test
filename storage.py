"""Saves and loads the to-do list from a JSON file."""
import json
import os

DATA_FILE = "tasks.json"


def load_tasks(path=DATA_FILE):
    if not os.path.exists(path):
        return []
    try:
        f = open(path)
        return json.load(f)
    except:
        return []


def save_tasks(tasks, path=DATA_FILE):
    with open(path, "w") as f:
        json.dump(tasks, f)


def delete_file(name):
    os.remove("data/" + name)
