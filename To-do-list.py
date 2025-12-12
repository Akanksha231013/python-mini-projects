def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

def main():
    tasks = []

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        # Add task
        if choice == "1":
            task = input("Enter the task: ")
            tasks.append(task)
            print("Task added successfully!")

        # View tasks
        elif choice == "2":
            if not tasks:
                print("No tasks in the list.")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

        # Remove task
        elif choice == "3":
            if not tasks:
                print("No tasks to remove.")
            else:
                print("\nSelect a task number to remove:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

                try:
                    task_num = int(input("Enter task number: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("Invalid task number!")
                except ValueError:
                    print("Please enter a valid number!")

        # Exit program
        elif choice == "4":
            print("Exiting To-Do List App... Goodbye!")
            break

        else:
            print("Invalid choice! Please enter between 1-4.")

main()
