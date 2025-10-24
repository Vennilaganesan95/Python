# Course Enrollment Analyzer

# Step 1: Store Python and Java student names in sets
python_students = {"Alice", "Bob", "Charlie", "David"}
java_students = {"Charlie", "Eve", "Frank", "Bob"}

print("Python Students:", python_students)
print("Java Students:", java_students)

# Step 2: Find students enrolled in both (intersection)
both_courses = python_students.intersection(java_students)
print("\nStudents in BOTH courses:", both_courses)

# Step 3: Find exclusive Python students (difference)
only_python = python_students.difference(java_students)
print("Students ONLY in Python:", only_python)

# Step 4: Combine both courses (union)
all_students = python_students.union(java_students)
print("All students (Python OR Java):", all_students)

# Step 5: Find students in only one course (symmetric_difference)
only_one_course = python_students.symmetric_difference(java_students)
print("Students in ONLY one course:", only_one_course)
