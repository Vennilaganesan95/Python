# Student Attendance Checker

# Step 1: Store enrolled and present students in sets
enrolled_students = {"Alice", "Bob", "Charlie", "David", "Eve"}
present_students = {"Alice", "Charlie"}

print("Enrolled Students:", enrolled_students)
print("Present Students:", present_students)

# Step 2: Find absentees using difference()
absentees = enrolled_students.difference(present_students)
print("\nAbsent Students:", absentees)

# Step 3: Add latecomers using add() or update()
# Adding one latecomer
present_students.add("Eve")
# Adding multiple latecomers at once
present_students.update({"Bob"})

print("\nUpdated Present Students:", present_students)

# Step 4: Recalculate absentees
absentees = enrolled_students.difference(present_students)
print("Updated Absent Students:", absentees)
