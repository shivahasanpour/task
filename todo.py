import json
import os

FILE_PATH = "todo_list.json"


def load_tasks():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(tasks, title):
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {"id": next_id, "title": title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {title}")


def delete_task(tasks, task_id):
    for task in tasks[:]:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task {task_id} deleted.")
            return
    print(f"Task with id {task_id} not found.")


def toggle_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            status = "completed" if task["completed"] else "incomplete"
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}.")
            return
    print(f"Task with id {task_id} not found.")


def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print("\n--- To-Do List ---")
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        print(f"[{status}] {task['id']}. {task['title']}")
    print()


def print_menu():
    print("1. Add task")
    print("2. Delete task")
    print("3. Toggle task (complete/incomplete)")
    print("4. List tasks")
    print("5. Exit")


def main():
    tasks = load_tasks()
    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                add_task(tasks, title)
            else:
                print("Title cannot be empty.")
        elif choice == "2":
            list_tasks(tasks)
            try:
                task_id = int(input("Enter task id to delete: "))
                delete_task(tasks, task_id)
            except ValueError:
                print("Invalid id.")
        elif choice == "3":
            list_tasks(tasks)
            try:
                task_id = int(input("Enter task id to toggle: "))
                toggle_task(tasks, task_id)
            except ValueError:
                print("Invalid id.")
        elif choice == "4":
            list_tasks(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
