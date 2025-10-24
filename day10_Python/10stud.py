# Initial data: {student_name: {subject: mark}}
students = {
    "Alice": {"Math": 80, "Physics": 75, "Chemistry": 90},
    "Bob": {"Math": 55, "Physics": 65, "Chemistry": 70},
    "Charlie": {"Math": 45, "Physics": 50},
}

# Add new student
def add_student(name):
    if name not in students:
        students[name] = {}
        print(f"Added student: {name}")
    else:
        print(f"Student {name} already exists.")

# Add or update subject marks for a student
def update_mark(name, subject, mark):
    if name in students:
        students[name][subject] = mark
        print(f"Updated {name}'s mark for {subject} to {mark}")
    else:
        print(f"Student {name} not found!")

# Remove a student or a subject from a student
def remove_student(name):
    if students.pop(name, None):
        print(f"Removed student {name}")
    else:
        print(f"Student {name} not found!")

def remove_subject(name, subject):
    if name in students:
        if students[name].pop(subject, None) is not None:
            print(f"Removed subject {subject} from {name}")
        else:
            print(f"Subject {subject} not found for {name}")
    else:
        print(f"Student {name} not found!")

# List all students and their average marks
def list_averages():
    print("\nStudent Averages:")
    for name, marks in students.items():
        if marks:
            avg = sum(marks.values()) / len(marks)
            print(f"{name}: {avg:.2f}")
        else:
            print(f"{name}: No subjects")

# Identify topper by total marks
def find_topper():
    topper = None
    highest_total = -1
    for name, marks in students.items():
        total = sum(marks.values())
        if total > highest_total:
            highest_total = total
            topper = name
    print(f"\nTopper: {topper} with total marks {highest_total}")

# Use .get() to safely get marks (demo function)
def get_mark(name, subject):
    mark = students.get(name, {}).get(subject)
    if mark is not None:
        print(f"{name}'s mark in {subject}: {mark}")
    else:
        print(f"No mark found for {name} in {subject}")

# Dictionary comprehension to list passed students (average > 50)
passed_students = {name: sum(marks.values()) / len(marks) 
                   for name, marks in students.items() if marks and (sum(marks.values()) / len(marks)) > 50}

# Example usage
add_student("Diana")
update_mark("Diana", "Math", 70)
update_mark("Diana", "Physics", 60)
remove_subject("Charlie", "Physics")
remove_student("Bob")
list_averages()
find_topper()
get_mark("Alice", "Math")
get_mark("Charlie", "Physics")
print("\nPassed Students (avg > 50):", passed_students)
