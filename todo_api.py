from todo_logic import add_task


class TodoAPI:
    def __init__(self):
        self.tasks = []

    def create(self, title: str, priority: int = 3) -> dict:
        return add_task(self.tasks, title, priority)

    def list_all(self) -> list:
        return self.tasks
