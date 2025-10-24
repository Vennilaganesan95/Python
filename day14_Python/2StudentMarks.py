# ===== Student Marks Recorder (CSV-based) =====

import csv
import os

filename = "student_marks.csv"

# ===== Functions =====

def add_student(name, roll, marks):
    """Add student record to CSV file"""
    file_exists = os.path.isfile(filename)
    with open(filename, "a", newline="") as csvfile:
        writer = csv.writer(csvfile)
        if not file_exists:
            writer.writerow(["Name", "Roll", "Marks"])  # Write header if file doesn't exist
        writer.writerow([name, roll, marks])
    print(f"Added student: {name}, Roll: {roll}, Marks: {marks}")

def view_students():
    """View all student records"""
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"{filename} not found.")
    with open(filename, "r") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        print("\nStudent Records:")
        for row in reader:
            print(f"Name: {row[0]}, Roll: {row[1]}, Marks: {row[2]}")

def calculate_average():
    """Calculate average marks"""
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"{filename} not found.")
    total, count = 0, 0
    with open(filename, "r") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        for row in reader:
            total += float(row[2])
            count += 1
    average = total / count if count else 0
    print(f"\nAverage Marks: {average:.2f}")
    return average

def get_topper():
    """Get student with highest marks"""
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"{filename} not found.")
    topper = None
    highest = -1
    with open(filename, "r") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        for row in reader:
            marks = float(row[2])
            if marks > highest:
                highest = marks
                topper = row[0]
    print(f"Topper: {topper} with {highest} marks")
    return topper, highest


# ===== Example Usage =====

# Add students
add_student("Alex", 101, 85)
add_student("Liam", 102, 92)
add_student("Emma", 103, 78)

# View all students
view_students()

# Calculate average marks
calculate_average()

# Get topper
get_topper()
