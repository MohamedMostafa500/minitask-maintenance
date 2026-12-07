# Task Management System
# Student: Mohammed Mostafa Mohammed

def add_task(tasks, title):
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty!")

    title = title.strip()
    tasks.append(title)


def show_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def remove_task(tasks, title):
    title = title.strip()

    if title in tasks:
        tasks.remove(title)
        return True

    return False


def count_tasks(tasks):
    return len(tasks)


# New Feature: Search Tasks
def search_tasks(tasks, keyword):
    keyword = keyword.strip().lower()

    results = []

    for task in tasks:
        if keyword in task.lower():
            results.append(task)

    return results


def main():
    tasks = []

    while True:
        print("\n===== Task Management System =====")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Remove Task")
        print("4. Count Tasks")
        print("5. Search Tasks")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")

            try:
                add_task(tasks, title)
                print("Task added successfully!")
            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            title = input("Enter task to remove: ")

            if remove_task(tasks, title):
                print("Task removed successfully!")
            else:
                print("Task not found.")

        elif choice == "4":
            print("Total tasks:", count_tasks(tasks))

        elif choice == "5":
            keyword = input("Enter search keyword: ")
            results = search_tasks(tasks, keyword)

            if results:
                print("\nSearch Results:")
                for task in results:
                    print("-", task)
            else:
                print("No matching tasks found.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()