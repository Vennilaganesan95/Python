# ===== Simple Text-Based Diary App =====

import os
from datetime import datetime

# Directory to store diary entries
DIARY_DIR = "diary_entries"
if not os.path.exists(DIARY_DIR):
    os.makedirs(DIARY_DIR)

# ===== Helper Functions =====

def get_filename(date=None):
    """Return the diary filename for a given date (or today)."""
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    return os.path.join(DIARY_DIR, f"{date}.txt")

def write_entry():
    """Write today's diary entry."""
    filename = get_filename()
    entry = input("Write your diary entry:\n")
    try:
        with open(filename, "a") as file:
            file.write(entry + "\n")
        print(f"Entry saved for {filename}")
    except Exception as e:
        print(f"Error writing entry: {e}")

def view_entry(date=None):
    """View diary entry for a specific date."""
    filename = get_filename(date)
    try:
        with open(filename, "r") as file:
            content = file.read()
        print(f"\nDiary Entry for {filename}:\n")
        print(content)
    except FileNotFoundError:
        print(f"No entry found for {filename}")
    except Exception as e:
        print(f"Error reading entry: {e}")

def edit_entry(date=None):
    """Edit diary entry for a specific date."""
    filename = get_filename(date)
    try:
        if not os.path.isfile(filename):
            print(f"No entry found for {filename}")
            return
        with open(filename, "r") as file:
            content = file.read()
        print(f"\nCurrent Entry:\n{content}")
        new_content = input("Enter new content (this will replace existing entry):\n")
        with open(filename, "w") as file:
            file.write(new_content + "\n")
        print("Entry updated successfully.")
    except Exception as e:
        print(f"Error editing entry: {e}")

# ===== Main Menu =====
def diary_menu():
    while True:
        print("\n--- Diary Menu ---")
        print("1. Write today's entry")
        print("2. View entry")
        print("3. Edit entry")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            write_entry()
        elif choice == "2":
            date = input("Enter date to view (YYYY-MM-DD) or press Enter for today: ")
            view_entry(date if date else None)
        elif choice == "3":
            date = input("Enter date to edit (YYYY-MM-DD) or press Enter for today: ")
            edit_entry(date if date else None)
        elif choice == "4":
            print("Exiting Diary App.")
            break
        else:
            print("Invalid choice. Please try again.")

# ===== Run Diary App =====
if __name__ == "__main__":
    diary_menu()
