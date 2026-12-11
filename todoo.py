
FILENAME = "tasks.txt"


def load_tasks():
    tasks = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                task = line.strip()
                if task:
                    tasks.append(task)
    except FileNotFoundError:
        pass
    return tasks


def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(i, ".", task)


def add_task(tasks):
    task = input("Enter a new task: ").strip()

    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")


def remove_task(tasks):
    if not tasks:
        print("\nNothing to remove.")
        return

    view_tasks(tasks)

    choice = input("Enter task number to remove: ")

    if choice.isdigit():
        index = int(choice) - 1

        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(tasks)
            print("Removed:", removed)
        else:
            print("Invalid task number.")
    else:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
