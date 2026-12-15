"""Small helper functions for the to-do app."""
from datetime import date


def parse_due_date(text):
    """Turn '2026-12-31' into a date."""
    year, month, day = text.split("-")
    return date(int(year), int(month), int(day))


def is_overdue(due, today):
    return due < today


def percent_done(tasks):
    done = len([t for t in tasks if t["done"]])
    if not tasks:
        return 0
    return round(done / len(tasks) * 100)


def short_title(title, limit=20):
    if len(title) > limit:
        if limit <= 3:
            return title[:limit]
        return title[:limit - 3] + "..."
    return title
