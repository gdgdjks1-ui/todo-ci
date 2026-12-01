from todo_logic import add_task, format_todo


def main():
    tasks = []
    add_task(tasks, "Сдать СРОП по CI/CD", priority=1)
    for task in tasks:
        print(format_todo(task["title"], task["priority"], task["done"]))


if __name__ == "__main__":
    main()
