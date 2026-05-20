from models.task import Task
from services.manager import TaskManager
from storage.file_handler import FileHandler


def menu():
    print("\n=== TO-DO LIST MANAGER ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Remove Task")
    print("5. Save Tasks")
    print("6. Exit")


manager = TaskManager()

while True:

    menu()

    choice = input("Choose option: ")

    if choice == "1":

        title = input("Task title: ")
        description = input("Description: ")
        priority = input("Priority (Low/Medium/High): ")

        task = Task(title, description, priority)

        manager.add_task(task)

        print("Task added successfully!")

    elif choice == "2":

        manager.show_tasks()

    elif choice == "3":

        title = input("Enter task title to complete: ")

        for task in manager.tasks:

            if task.title == title:
                task.complete_task()
                print("Task completed!")

    elif choice == "4":

        title = input("Enter task title to remove: ")

        manager.remove_task(title)

        print("Task removed!")

    elif choice == "5":

        FileHandler.save_json(manager.tasks)

        FileHandler.save_csv(manager.tasks)

        print("Tasks saved!")

    elif choice == "6":

        print("Goodbye!")
        break

    else:
        print("Invalid option!")