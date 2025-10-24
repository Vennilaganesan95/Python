# Attendance data: (date, (students present...))
attendance = [
    ("2025-08-01", ("Alice", "Bob", "Charlie")),
    ("2025-08-02", ("Bob", "Charlie")),
    ("2025-08-03", ("Alice", "Charlie")),
    ("2025-08-04", ("Alice", "Bob")),
    ("2025-08-05", ("Alice", "Bob", "Charlie")),
]

# 1. Access specific day's attendance using slicing (e.g., last 3 days)
last_3_days = attendance[-3:]
print("Attendance for last 3 days:")
for date, students in last_3_days:
    print(f"Date: {date}, Present: {students}")

# 2. Count how many days a student was present using .count()
# We need to check each day's student tuple for the student's presence
def count_attendance(student_name):
    return sum(student_name in day[1] for day in attendance)

student_to_check = "Alice"
days_present = count_attendance(student_to_check)
print(f"\n{student_to_check} was present on {days_present} days.")

# 3. Use tuple unpacking to display attendance nicely
print("\nFull attendance report:")
for date, students in attendance:
    print(f"Date: {date}")
    for student in students:
        print(f" - {student}")
