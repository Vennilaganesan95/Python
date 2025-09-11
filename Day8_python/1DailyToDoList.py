# Daily To-Do List Manager

tasks = []
completed_tasks = []

while True:
    print("\n--- Daily To-Do List Manager ---")
    print("1. Add Task")
    print("2. Insert Task at Position")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. View Tasks")
    print("6. View Summary")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        print(f"✅ Task '{task}' added.")

    elif choice == "2":
        task = input("Enter the task: ")
        position = int(input("Enter position (starting from 1): ")) - 1
        if 0 <= position <= len(tasks):
            tasks.insert(position, task)
            print(f"✅ Task '{task}' inserted at position {position+1}.")
        else:
            print("⚠ Invalid position.")

    elif choice == "3":
        if tasks:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
            index = int(input("Enter task number to mark as completed: ")) - 1
            if 0 <= index < len(tasks):
                completed_task = tasks.pop(index)
                completed_tasks.append(completed_task)
                print(f"✔ Task '{completed_task}' marked as completed.")
            else:
                print("⚠ Invalid task number.")
        else:
            print("⚠ No tasks to complete.")

    elif choice == "4":
        if tasks:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
            index = int(input("Enter task number to remove: ")) - 1
            if 0 <= index < len(tasks):
                removed_task = tasks.pop(index)
                print(f"🗑 Task '{removed_task}' removed.")
            else:
                print("⚠ Invalid task number.")
        else:
            print("⚠ No tasks to remove.")

    elif choice == "5":
        if tasks:
            print("\n📋 Your To-Do List:")
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t}")
        else:
            print("📭 No tasks for today.")

    elif choice == "6":
        print("\n📊 Summary:")
        print(f"Total tasks: {len(tasks) + len(completed_tasks)}")
        print(f"Completed tasks: {len(completed_tasks)}")
        print(f"Pending tasks: {len(tasks)}")

    elif choice == "7":
        print("👋 Exiting Daily To-Do List Manager. Have a productive day!")
        break

    else:
        print("⚠ Invalid choice. Please select a valid option.")
