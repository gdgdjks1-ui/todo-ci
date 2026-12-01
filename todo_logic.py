PRIORITY_MARKS = {
    1: " (!!!)",
    2: " (!)",
    3: "",
}


def format_todo(title: str, priority: int = 3, done: bool = False) -> str:
    status = "[x]" if done else "[ ]"
    mark = PRIORITY_MARKS.get(priority, "")
    return f"{status} {title}{mark}"


def add_task(tasks: list, title: str, priority: int = 3) -> dict:
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority,
        "done": False,
    }
    tasks.append(task)
    return task
