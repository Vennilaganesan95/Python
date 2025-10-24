# ===== Daily Task Manager App =====

from datetime import datetime

# Get today's date for filename
today = datetime.now().strftime("%Y-%m-%d")
filename = f"{today}.txt"

# ===== Functions =====

def add_task(task):
    """Add a task to today's file"""
    with open(filename, "a") as file:  # Append mode
        file.write(task + "\n")
    print(f"Task added: {task}")

def view_tasks():
    """View all tasks from today's file"""
    try:
        with open(filename, "r") as file:
            tasks = file.readlines()
            if tasks:
                print(f"\nTasks for {today}:")
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task.strip()}")
            else:
                print("No tasks found for today.")
    except FileNotFoundError:
        print("No tasks file found for today.")

def delete_task(task_number):
    """Delete a specific task by number"""
    try:
        with open(filename, "r") as file:
            tasks = file.readlines()

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            with open(filename, "w") as file:  # Overwrite file
                file.writelines(tasks)
            print(f"Task deleted: {removed_task.strip()}")
        else:
            print("Invalid task number.")
    except FileNotFoundError:
        print("No tasks file found for today.")


# ===== Example Usage =====

# Add tasks
add_task("Complete Python project")
add_task("Go for a walk")
add_task("Read a book")

# View tasks
view_tasks()

# Delete a task (example: delete task number 2)
delete_task(2)

# View tasks again
view_tasks()
