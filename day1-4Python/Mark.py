# Student Grading System

# Input marks
marks = float(input("Enter the student's marks (out of 100): "))

# Determine grade
if marks >= 90:
    grade = 'A'
elif marks >= 75:
    grade = 'B'
elif marks >= 60:
    grade = 'C'
else:
    grade = 'Fail'

# Output the result
print(f"Marks: {marks} → Grade: {grade}")
