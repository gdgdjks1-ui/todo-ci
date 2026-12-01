from todo_logic import add_task, format_todo


def test_format_high_priority():
    assert format_todo("Важная задача", priority=1) == "[ ] Важная задача (!!!)"


def test_format_normal_priority():
    assert format_todo("Обычная задача", priority=3) == "[ ] Обычная задача"


def test_format_done_task():
    assert format_todo("Готово", priority=2, done=True) == "[x] Готово (!)"


def test_add_task():
    tasks = []
    task = add_task(tasks, "Тест", priority=1)
    assert len(tasks) == 1
    assert task["title"] == "Тест"
    assert task["priority"] == 1
