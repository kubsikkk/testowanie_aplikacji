from app import add_task, show_tasks, remove_task, tasks

def setup_function():
    tasks.clear()

def test_add_task():
    add_task("Nauka Pythona")
    assert "Nauka Pythona" in show_tasks()

def test_remove_task():
    add_task("Zakupy")
    remove_task("Zakupy")
    assert "Zakupy" not in show_tasks()

def test_empty_task():
    result = add_task("")
    assert result == "Zadanie nie może być puste"