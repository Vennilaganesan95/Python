# List of employee names
employees = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]

# Dictionary to store attendance
attendance = {name: [] for name in employees}

# Track attendance for 5 days
for day in range(1, 6):
    print(f"\nDay {day} Attendance")
    for roll, name in enumerate(employees, start=1):
        status = input(f"Roll {roll}: Is {name} present? (P/A): ").strip().upper()
        if status not in ['P', 'A']:
            print("Invalid input. Marked as Absent by default.")
            status = 'A'
        attendance[name].append(status)

# Print attendance summary
print("\n--- Attendance Summary ---")
for roll, (name, record) in enumerate(attendance.items(), start=1):
    total_present = record.count('P')
    print(f"Roll {roll}: {name} - Present {total_present}/5 days: {record}")
