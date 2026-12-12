tasks = []

def add_task(task):
    if not task:
        return "Zadanie nie może być puste"
    tasks.append(task)
    return "Dodano zadanie"

def show_tasks():
    return tasks

def remove_task(task):
    if task in tasks:
        tasks.remove(task)
        return "Usunięto zadanie"
    return "Nie znaleziono zadania"