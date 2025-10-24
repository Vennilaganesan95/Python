# ===== System Log Tracker =====

import os
from datetime import datetime

# Create logs folder if it doesn't exist
if not os.path.exists("logs"):
    os.makedirs("logs")

def log_function_call(func):
    """Decorator to log every time a function runs"""
    def wrapper(*args, **kwargs):
        # Call the actual function
        result = func(*args, **kwargs)

        # Prepare log file based on today's date
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = f"logs/{today}.txt"

        # Read current number of log entries
        count = 0
        if os.path.isfile(log_file):
            with open(log_file, "r") as f:
                count = len(f.readlines())

        # Rotate log if more than 10 entries
        if count >= 10:
            base, ext = os.path.splitext(log_file)
            log_file = f"{base}_{count//10}_rotated{ext}"

        # Write log entry
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"{timestamp} - Function '{func.__name__}' called\n"
        with open(log_file, "a") as f:
            f.write(log_entry)

        print(f"Log entry written: {log_entry.strip()}")
        return result
    return wrapper

# ===== Example Function =====
@log_function_call
def sample_task(task_name):
    print(f"Executing task: {task_name}")

# ===== Example Usage =====
for i in range(12):
    sample_task(f"Task {i+1}")
