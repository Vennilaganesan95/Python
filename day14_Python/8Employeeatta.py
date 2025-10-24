# ===== Employee Attendance Register =====

import csv
import os
from datetime import datetime

filename = "attendance.csv"

# ===== Functions =====

def mark_attendance(employee_name):
    """Mark attendance for an employee"""
    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_exists = os.path.isfile(filename)
    
    try:
        with open(filename, "a", newline="") as csvfile:
            writer = csv.writer(csvfile)
            if not file_exists:
                writer.writerow(["Employee Name", "Date & Time"])  # Header
            writer.writerow([employee_name, date_time])
        print(f"Attendance marked for {employee_name} at {date_time}")
    except Exception as e:
        print(f"Error marking attendance: {e}")

def view_attendance(employee_name=None):
    """View attendance records; filter by employee if provided"""
    if not os.path.isfile(filename):
        print(f"No attendance file found.")
        return
    
    try:
        with open(filename, "r") as csvfile:
            reader = csv.reader(csvfile)
            headers = next(reader)
            print("\nAttendance Records:")
            for row in reader:
                if employee_name:
                    if row[0].lower() == employee_name.lower():
                        print(f"{row[0]} | {row[1]}")
                else:
                    print(f"{row[0]} | {row[1]}")
    except Exception as e:
        print(f"Error reading attendance: {e}")


# ===== Example Usage =====

# Mark attendance
mark_attendance("Alex")
mark_attendance("Liam")
mark_attendance("Emma")

# View all attendance
view_attendance()

# View attendance for a specific employee
view_attendance("Alex")
