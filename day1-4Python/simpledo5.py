tasks = []  # Empty task list

while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        task = input("Enter the task to add: ").strip()
        if task:
            tasks.append(task)
            print(f"✅ Task added: {task}")
        else:
            print("❌ Task cannot be empty.")

    elif choice == "2":
        if tasks:
            print("\n📋 Your Tasks:")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
        else:
            print("📭 No tasks to show.")

    elif choice == "3":
        if not tasks:
            print("❌ No tasks to remove.")
            continue

        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
        
        try:
            index = int(input("Enter task number to remove: "))
            if 1 <= index <= len(tasks):
                removed = tasks.pop(index - 1)
                print(f"🗑️ Removed task: {removed}")
            else:
                print("❌ Invalid task number.")
        except ValueError:
            print("❌ Please enter a valid number.")

    elif choice == "4":
        print("👋 Exiting To-Do List App. Goodbye!")
        break

    else:
        print("❌ Invalid option. Please choose 1, 2, 3, or 4.")
        continue
