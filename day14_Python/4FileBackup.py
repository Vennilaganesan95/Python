# ===== File Backup Utility =====

import os

# ===== Functions =====

def backup_file(source_path):
    """Create a backup of the given source file"""
    try:
        if not os.path.isfile(source_path):
            print(f"Source file '{source_path}' does not exist.")
            return

        # Generate backup filename
        base, ext = os.path.splitext(source_path)
        backup_path = f"{base}_backup{ext}"

        # Check if backup already exists
        if os.path.isfile(backup_path):
            print(f"Backup file '{backup_path}' already exists. Overwriting...")

        # Read from source and write to backup
        with open(source_path, "r") as src_file:
            content = src_file.read()

        with open(backup_path, "w") as backup_file:
            backup_file.write(content)

        print(f"Backup created successfully: {backup_path}")

    except FileNotFoundError:
        print("Error: Source file not found.")
    except PermissionError:
        print("Error: Permission denied.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# ===== Example Usage =====

# Provide the path to the source file
source_file = "example.txt"

# Create a backup
backup_file(source_file)
