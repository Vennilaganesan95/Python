# ===== File Explorer with Metadata Viewer =====

import os
from datetime import datetime

# ===== Functions =====

def explore_folder(folder_path):
    """List files with metadata and export report"""
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return

    files = os.listdir(folder_path)
    if not files:
        print("No files found in the folder.")
        return

    report_lines = []
    print(f"\nFiles in '{folder_path}':\n")
    for file_name in files:
        file_path = os.path.join(folder_path, file_name)
        if os.path.isfile(file_path):
            size = os.path.getsize(file_path)
            ctime = datetime.fromtimestamp(os.path.getctime(file_path)).strftime("%Y-%m-%d %H:%M:%S")
            mtime = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime("%Y-%m-%d %H:%M:%S")
            line = f"{file_name} | Size: {size} bytes | Created: {ctime} | Modified: {mtime}"
            print(line)
            report_lines.append(line)

    # Export report
    report_file = os.path.join(folder_path, "file_report.txt")
    try:
        with open(report_file, "w") as f:
            f.write("\n".join(report_lines))
        print(f"\nReport exported successfully to {report_file}")
    except Exception as e:
        print(f"Error exporting report: {e}")


# ===== Example Usage =====

folder = input("Enter folder path to explore: ")
explore_folder(folder)
