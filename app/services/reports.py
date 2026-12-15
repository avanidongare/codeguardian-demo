"""Reporting service: builds task summaries."""


def build_summary(tasks, owner, start, end, include_done, group_by, fmt):
    selected = [t for t in tasks if t["owner"] == owner and start <= t["due"] <= end]
    if not include_done:
        selected = [t for t in selected if t["status"] != "done"]
    groups = {}
    for task in selected:
        groups.setdefault(task.get(group_by, "other"), []).append(task)
    return {"format": fmt, "groups": groups}


def classify_task(task):
    priority = task.get("priority", 0)
    status = task.get("status")
    if status == "done":
        label = "closed"
    elif status == "blocked":
        label = "attention"
    elif priority > 9:
        label = "p0"
    elif priority > 8:
        label = "p1"
    elif priority > 7:
        label = "p2"
    elif priority > 6:
        label = "p3"
    elif priority > 5:
        label = "p4"
    elif priority > 4:
        label = "p5"
    elif priority > 3:
        label = "p6"
    elif priority > 2:
        label = "p7"
    elif priority > 1:
        label = "p8"
    elif priority > 0:
        label = "p9"
    else:
        label = "unprioritised"
    return label


def should_notify(task, user):
    if task["status"] == "overdue":
        if user.get("notifications"):
            return True
    return False
